"""Shared VM snapshot storage. Values are immutable native ints/strings.

Only a written page is copied; older rollback snapshots remain independent.
Weak interning also compacts repeated data when reading pre-0.1.8 saves.
"""
import collections
from collections.abc import MutableMapping, MutableSequence, MutableSet
import copy
import weakref

_pages=weakref.WeakValueDictionary()
_lists=weakref.WeakValueDictionary()
_tables=weakref.WeakValueDictionary()


def copy_native(value, memo):
    """Copy nested VM data without dispatching deepcopy for every scalar."""
    kind=type(value)
    if kind in (int,str,float,bool,type(None),bytes):return value
    cached=memo.get(id(value))
    if cached is not None:return cached
    if kind is dict:
        result={};memo[id(value)]=result
        result.update((key,copy_native(item,memo)) for key,item in value.items())
        return result
    if kind is list:
        result=[];memo[id(value)]=result
        result.extend(copy_native(item,memo) for item in value)
        return result
    return copy.deepcopy(value,memo)


class SnapshotSet(MutableSet):
    """CG names shared by rollback states until a new name is unlocked."""
    def __init__(self,items=()):self._items=set(items);self._shared=False
    def __contains__(self,item):return item in self._items
    def __iter__(self):return iter(self._items)
    def __len__(self):return len(self._items)
    def _write(self):
        if self._shared:self._items=self._items.copy();self._shared=False
    def add(self,item):
        if item not in self._items:self._write();self._items.add(item)
    def discard(self,item):
        if item in self._items:self._write();self._items.discard(item)
    def update(self,items):
        for item in items:self.add(item)
    def __deepcopy__(self,memo):
        result=object.__new__(type(self));memo[id(self)]=result
        result._items=self._items;result._shared=self._shared=True
        return result
    def __getstate__(self):return self._items
    def __setstate__(self,items):self._items=items;self._shared=True

class _Page:
    def __init__(self,items):self.items=dict(items)
    def __reduce__(self):return _intern_page,(tuple(sorted(self.items.items())),)

def _intern_page(items):
    page=_pages.get(items)
    if page is None:
        page=_Page(items);_pages[items]=page
    return page

class SnapshotMap(MutableMapping):
    """Integer-keyed map with 64-key pages and copy-on-write snapshots."""
    def __init__(self,source=()):
        grouped={}
        for key,value in dict(source).items():
            grouped.setdefault(key>>6,{})[key]=value
        self._pages={n:_intern_page(tuple(sorted(p.items()))) for n,p in grouped.items()}
        self._owned=set();self._length=sum(len(p.items) for p in self._pages.values())
    def __len__(self):return self._length
    def __iter__(self):
        for page in self._pages.values():yield from page.items
    def __getitem__(self,key):return self._pages[key>>6].items[key]
    def get(self,key,default=None):
        page=self._pages.get(key>>6)
        return page.items.get(key,default) if page is not None else default
    def _write_page(self,bucket):
        if bucket not in self._owned:
            old=self._pages.get(bucket)
            self._pages[bucket]=_Page(old.items if old is not None else ())
            self._owned.add(bucket)
        return self._pages[bucket].items
    def __setitem__(self,key,value):
        page=self._write_page(key>>6)
        if key not in page:self._length+=1
        page[key]=value
    def __delitem__(self,key):
        # Validate before creating a private page, including missing buckets.
        self[key]
        page=self._write_page(key>>6);del page[key];self._length-=1
        if not page:
            del self._pages[key>>6];self._owned.discard(key>>6)
    def __deepcopy__(self,memo):
        result=object.__new__(type(self));memo[id(self)]=result
        result._pages=self._pages.copy();result._length=self._length
        self._owned.clear();result._owned=set()
        return result
    def __getstate__(self):return self._pages,self._length
    def __setstate__(self,state):
        self._pages,self._length=state;self._owned=set()
    def __repr__(self):return repr(dict(self.items()))

class _ListBlock:
    def __init__(self,items):self.items=list(items)
    def __reduce__(self):return _intern_list,(tuple(self.items),)

def _intern_list(items):
    block=_lists.get(items)
    if block is None:
        block=_ListBlock(items);_lists[items]=block
    return block

class SnapshotList(MutableSequence):
    """Integer data segment; clone shares it until the next write."""
    def __init__(self,items=()):self._block=_intern_list(tuple(items));self._shared=True
    def __len__(self):return len(self._block.items)
    def __iter__(self):return iter(self._block.items)
    def __getitem__(self,key):return self._block.items[key]
    def _write(self):
        if self._shared:
            self._block=_ListBlock(self._block.items);self._shared=False
        return self._block.items
    def __setitem__(self,key,value):self._write()[key]=value
    def __delitem__(self,key):del self._write()[key]
    def insert(self,key,value):self._write().insert(key,value)
    def __deepcopy__(self,memo):
        result=object.__new__(type(self));memo[id(self)]=result
        result._block=self._block;result._shared=self._shared=True
        return result
    def __getstate__(self):return self._block
    def __setstate__(self,block):self._block=block;self._shared=True
    def __repr__(self):return repr(self._block.items)
    def __eq__(self,other):
        return self._block.items==(other._block.items if isinstance(other,SnapshotList) else other)

class ReadOnlyTable:
    def __init__(self,cells,pool):self.cells=tuple(cells);self.pool=dict(pool)
    def __getitem__(self,index):return (self.cells,self.pool)[index]
    def __deepcopy__(self,memo):return self
    def __reduce__(self):return read_only_table,(self.cells,tuple(sorted(self.pool.items())))

def read_only_table(cells,pool):
    key=tuple(cells),tuple(sorted(dict(pool).items()))
    table=_tables.get(key)
    if table is None:
        table=ReadOnlyTable(*key);_tables[key]=table
    return table

class BoundedCache(collections.OrderedDict):
    """Derived display data, deliberately outside Ren'Py's rollback store."""
    def __init__(self,limit):super().__init__();self.limit=limit
    def __getitem__(self,key):
        value=super().__getitem__(key);self.move_to_end(key);return value
    def get(self,key,default=None):
        try:return self[key]
        except KeyError:return default
    def __setitem__(self,key,value):
        super().__setitem__(key,value);self.move_to_end(key)
        while len(self)>self.limit:self.popitem(last=False)

image_cache=BoundedCache(512)
animation_clocks=BoundedCache(128)
scene_cache=BoundedCache(2)
mask_controls=BoundedCache(12)
