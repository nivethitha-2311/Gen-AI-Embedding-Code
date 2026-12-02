import tensorflow as tf

 

# Create two sample vectors / Tensors for word i

a = tf.constant([1.0, 2.0])

b = tf.constant([2.0, 4.0])

 

# Calculate cosine similarity

similarity = tf.reduce_sum(a * b) / (

    tf.norm(a) * tf.norm(b)

)

print(similarity)