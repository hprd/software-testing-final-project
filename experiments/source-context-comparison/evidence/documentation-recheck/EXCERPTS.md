# Recovered documentation and source

Raw slices extracted by JavaParser from the pinned Commons Lang source and JUnit 5.14.4 source JAR. Spoon extracted matching overloads independently; see its JSON output. These are direct declarations, not complete inherited/linked contracts.

## org.apache.commons.lang3.stream.Streams.<E>of(java.util.Enumeration<E>)

### Javadoc

```java
    /**
     * Streams the elements of the given enumeration in order.
     *
     * @param <E> The enumeration element type.
     * @param enumeration The enumeration to stream.
     * @return A new stream.
     * @since 3.13.0
     */
```

### Implementation

```java
    public static <E> Stream<E> of(final Enumeration<E> enumeration) {
        return StreamSupport.stream(new EnumerationSpliterator<>(Long.MAX_VALUE, Spliterator.ORDERED, enumeration), false);
    }
```

## org.junit.jupiter.api.Assertions.assertEquals(int,int)

### Javadoc

```java
	/**
	 * <em>Assert</em> that {@code expected} and {@code actual} are equal.
	 */
```

### Implementation

```java
	public static void assertEquals(int expected, int actual) {
		AssertEquals.assertEquals(expected, actual);
	}
```

## org.junit.jupiter.api.Assertions.assertEquals(java.lang.Object,java.lang.Object)

### Javadoc

```java
	/**
	 * <em>Assert</em> that {@code expected} and {@code actual} are equal.
	 * <p>If both are {@code null}, they are considered equal.
	 *
	 * @see Object#equals(Object)
	 */
```

### Implementation

```java
	public static void assertEquals(Object expected, Object actual) {
		AssertEquals.assertEquals(expected, actual);
	}
```

## org.junit.jupiter.api.Assertions.assertEquals(long,long)

### Javadoc

```java
	/**
	 * <em>Assert</em> that {@code expected} and {@code actual} are equal.
	 */
```

### Implementation

```java
	public static void assertEquals(long expected, long actual) {
		AssertEquals.assertEquals(expected, actual);
	}
```

## org.junit.jupiter.api.Assertions.assertFalse(boolean)

### Javadoc

```java
	/**
	 * <em>Assert</em> that the supplied {@code condition} is {@code false}.
	 */
```

### Implementation

```java
	public static void assertFalse(boolean condition) {
		AssertFalse.assertFalse(condition);
	}
```

## org.junit.jupiter.api.Assertions.assertTrue(boolean)

### Javadoc

```java
	/**
	 * <em>Assert</em> that the supplied {@code condition} is {@code true}.
	 */
```

### Implementation

```java
	public static void assertTrue(boolean condition) {
		AssertTrue.assertTrue(condition);
	}
```
