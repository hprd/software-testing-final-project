# Extracted reference excerpts

These are JavaParser source slices from the pinned JDK, selected for inspection. Spoon raw slices are in `spoon.json`. Supplementary lookups are explicitly selected by the harness, not discovered by call traversal.

## Hashtable.java#keys

`java/util/Hashtable.java`

```java
    public synchronized Enumeration<K> keys() {
        return this.<K>getEnumeration(KEYS);
    }
```

`java/util/Hashtable.java`

```java
    private <T> Enumeration<T> getEnumeration(int type) {
        if (count == 0) {
            return Collections.emptyEnumeration();
        } else {
            return new Enumerator<>(type, false);
        }
    }
```

`java/util/Hashtable.java`

```java
        Enumerator(int type, boolean iterator) {
            this.type = type;
            this.iterator = iterator;
        }
```

## ReferencePipeline.java#findFirst

`java/util/stream/ReferencePipeline.java`

```java
    @Override
    public final Optional<P_OUT> findFirst() {
        return evaluate(FindOps.makeRef(true));
    }
```

`java/util/stream/AbstractPipeline.java`

```java
    final <R> R evaluate(TerminalOp<E_OUT, R> terminalOp) {
        assert getOutputShape() == terminalOp.inputShape();
        if (linkedOrConsumed)
            throw new IllegalStateException(MSG_STREAM_LINKED);
        linkedOrConsumed = true;

        return isParallel()
               ? terminalOp.evaluateParallel(this, sourceSpliterator(terminalOp.getOpFlags()))
               : terminalOp.evaluateSequential(this, sourceSpliterator(terminalOp.getOpFlags()));
    }
```

`java/util/stream/FindOps.java`

```java
    @SuppressWarnings("unchecked")
    public static <T> TerminalOp<T, Optional<T>> makeRef(boolean mustFindFirst) {
        return (TerminalOp<T, Optional<T>>)
                (mustFindFirst ? FindSink.OfRef.OP_FIND_FIRST : FindSink.OfRef.OP_FIND_ANY);
    }
```

## Explicit lookup: Stream.java#findFirst

```java
    Optional<T> findFirst();
```

## Explicit lookup: ReferencePipeline.java#unordered

```java
    @Override
    public Stream<P_OUT> unordered() {
        if (!isOrdered())
            return this;
        return new StatelessOp<P_OUT, P_OUT>(this, StreamShape.REFERENCE, StreamOpFlag.NOT_ORDERED) {
            @Override
            Sink<P_OUT> opWrapSink(int flags, Sink<P_OUT> sink) {
                return sink;
            }
        };
    }
```

## Explicit lookup: FindOps.java#evaluateParallel

```java
        @Override
        public <P_IN> O evaluateParallel(PipelineHelper<T> helper,
                                         Spliterator<P_IN> spliterator) {
            // This takes into account the upstream ops flags and the terminal
            // op flags and therefore takes into account findFirst or findAny
            boolean mustFindFirst = StreamOpFlag.ORDERED.isKnown(helper.getStreamAndOpFlags());
            return new FindTask<>(this, mustFindFirst, helper, spliterator).invoke();
        }
```

## Explicit lookup: FindOps.java#doLeaf

```java
        @Override
        protected O doLeaf() {
            O result = helper.wrapAndCopyInto(op.sinkSupplier.get(), spliterator).get();
            if (!mustFindFirst) {
                if (result != null)
                    shortCircuit(result);
                return null;
            }
            else {
                if (result != null) {
                    foundResult(result);
                    return result;
                }
                else
                    return null;
            }
        }
```

## Explicit lookup: FindOps.java#onCompletion

```java
        @Override
        public void onCompletion(CountedCompleter<?> caller) {
            if (mustFindFirst) {
                    for (FindTask<P_IN, P_OUT, O> child = leftChild, p = null; child != p;
                         p = child, child = rightChild) {
                    O result = child.getLocalResult();
                    if (result != null && op.presentPredicate.test(result)) {
                        setLocalResult(result);
                        foundResult(result);
                        break;
                    }
                }
            }
            super.onCompletion(caller);
        }
```

## Explicit lookup: FindOps.java#evaluateSequential

```java
        @Override
        public <S> O evaluateSequential(PipelineHelper<T> helper,
                                        Spliterator<S> spliterator) {
            O result = helper.wrapAndCopyInto(sinkSupplier.get(), spliterator).get();
            return result != null ? result : emptyValue;
        }
```

## Explicit lookup: FindOps.java#accept

```java
        @Override
        public void accept(T value) {
            if (!hasValue) {
                hasValue = true;
                this.value = value;
            }
        }
```

## Explicit lookup: FindOps.java#accept

```java
            @Override
            public void accept(int value) {
                // Boxing is OK here, since few values will actually flow into the sink
                accept((Integer) value);
            }
```

## Explicit lookup: FindOps.java#accept

```java
            @Override
            public void accept(long value) {
                // Boxing is OK here, since few values will actually flow into the sink
                accept((Long) value);
            }
```

## Explicit lookup: FindOps.java#accept

```java
            @Override
            public void accept(double value) {
                // Boxing is OK here, since few values will actually flow into the sink
                accept((Double) value);
            }
```

## Explicit lookup: FindOps.java#cancellationRequested

```java
        @Override
        public boolean cancellationRequested() {
            return hasValue;
        }
```

## Explicit lookup: AbstractPipeline.java#isOrdered

```java
    final boolean isOrdered() {
        return StreamOpFlag.ORDERED.isKnown(combinedFlags);
    }
```

## Explicit lookup: StreamOpFlag.java#isKnown

```java
    boolean isKnown(int flags) {
        return (flags & preserve) == set;
    }
```

## Explicit lookup: Hashtable.java#hasMoreElements

```java
        public boolean hasMoreElements() {
            Entry<?,?> e = entry;
            int i = index;
            Entry<?,?>[] t = table;
            /* Use locals for faster loop iteration */
            while (e == null && i > 0) {
                e = t[--i];
            }
            entry = e;
            index = i;
            return e != null;
        }
```

## Explicit lookup: Hashtable.java#nextElement

```java
        @SuppressWarnings("unchecked")
        public T nextElement() {
            Entry<?,?> et = entry;
            int i = index;
            Entry<?,?>[] t = table;
            /* Use locals for faster loop iteration */
            while (et == null && i > 0) {
                et = t[--i];
            }
            entry = et;
            index = i;
            if (et != null) {
                Entry<?,?> e = lastReturned = entry;
                entry = e.next;
                return type == KEYS ? (T)e.key : (type == VALUES ? (T)e.value : (T)e);
            }
            throw new NoSuchElementException("Hashtable Enumerator");
        }
```
