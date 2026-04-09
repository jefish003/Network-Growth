Heir_nets is a network growth model which accounts for some features noted in human behavior, for instance humans tend to form friendships
with people nearby to their age. Similarly, people tend to have a maximum number of friendships they are able to establish and maintain. 
This network growth model has parameters \(r\) which accounts for the age range in which nodes are likely to connect to each other. For instance,
if \(r\) is set to 5, then a node which joins the network will attach to other nodes up to 5 steps previously. The parameter \(p\) controls 
the probablity that a node follows the rule set by \(r\), that is if \(r = 5\) and \(p = 0.9\) then the node will try to make 90% of its edges fit
within \(r\) previous nodes and 10% of its edges will be further out than \(r\). cond_type is the "conductance" distribution type. This is the 
distribution that the number of edges will be drawn from for each node that joins the network. This will allow some nodes to have a larger capacity
in terms of degree than other nodes. 
