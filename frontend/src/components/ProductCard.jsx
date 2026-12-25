import React from "react";
import { Link } from "react-router-dom";


function ProductCard({station_name, stock, price}){ 
    return(
        < Link to = {`products/${product.slug}`} >
       className = "block rounded lg: shadow p-2"
         <h4> product station_name:{station_name}</h4>
         <h4> product stock:{stock}</h4>
         <h4> product price:{price}</h4>
       </div>
       </Link>
    );
}



export default ProductCard;