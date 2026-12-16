package ioarriot.flink;

import java.nio.charset.StandardCharsets;
import org.apache.flink.api.common.serialization.SerializationSchema;
import org.apache.flink.types.Row;

/** Select the Kafka key or JSON value from a PyFlink row on the JVM. */
public final class RowFieldSchema implements SerializationSchema<Row> {
    private static final long serialVersionUID = 1L;
    private final int index;

    public RowFieldSchema(int index) {
        this.index = index;
    }

    @Override
    public byte[] serialize(Row row) {
        return ((String) row.getField(index)).getBytes(StandardCharsets.UTF_8);
    }
}
