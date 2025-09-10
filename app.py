import streamlit as st

def generate_arithmetic_sequence(first_term, common_difference, num_terms):
    """
    Generate an arithmetic sequence given the first term, common difference, and number of terms.
    
    Args:
        first_term (float): The first term of the sequence
        common_difference (float): The common difference between consecutive terms
        num_terms (int): The number of terms to generate
    
    Returns:
        list: A list containing the arithmetic sequence
    """
    sequence = []
    for n in range(num_terms):
        term = first_term + (n * common_difference)
        sequence.append(term)
    return sequence

def generate_geometric_sequence(first_term, common_ratio, num_terms):
    """
    Generate a geometric sequence given the first term, common ratio, and number of terms.
    
    Args:
        first_term (float): The first term of the sequence
        common_ratio (float): The common ratio between consecutive terms
        num_terms (int): The number of terms to generate
    
    Returns:
        list: A list containing the geometric sequence
    """
    sequence = []
    for n in range(num_terms):
        term = first_term * (common_ratio ** n)
        sequence.append(term)
    return sequence

def calculate_geometric_series_sum(first_term, common_ratio, num_terms):
    """
    Calculate the sum of a geometric series.
    
    Args:
        first_term (float): The first term of the series
        common_ratio (float): The common ratio between consecutive terms
        num_terms (int): The number of terms in the series
    
    Returns:
        float: The sum of the geometric series
    """
    if common_ratio == 1:
        return num_terms * first_term
    else:
        return first_term * (1 - common_ratio ** num_terms) / (1 - common_ratio)

def main():
    # Set page configuration
    st.set_page_config(
        page_title="Mathematical Sequence Generator",
        page_icon="🔢",
        layout="centered"
    )
    
    # App title and description
    st.title("🔢 Mathematical Sequence Generator")
    st.markdown("""
    Generate arithmetic or geometric sequences with detailed analysis and calculations.
    """)
    
    # Sequence type selection
    sequence_type = st.radio(
        "Choose Sequence Type:",
        ["Arithmetic Sequence", "Geometric Sequence"],
        horizontal=True,
        help="Select the type of mathematical sequence to generate"
    )
    
    if sequence_type == "Arithmetic Sequence":
        st.markdown("""
        **Arithmetic Sequence Formula:** aₙ = a₁ + (n-1) × d
        - a₁ = first term
        - d = common difference  
        - n = term position
        """)
        
        st.divider()
        
        # Create input section for arithmetic sequence
        st.subheader("Input Parameters")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            first_term = st.number_input(
                "First Term (a₁)",
                value=1.0,
                step=1.0,
                help="The first term of the arithmetic sequence"
            )
        
        with col2:
            common_difference = st.number_input(
                "Common Difference (d)",
                value=1.0,
                step=1.0,
                help="The constant difference between consecutive terms"
            )
        
        with col3:
            num_terms = st.number_input(
                "Number of Terms",
                min_value=1,
                max_value=1000,
                value=10,
                step=1,
                help="How many terms to generate (max: 1000)"
            )
        
        st.divider()
        
        # Input validation and sequence generation
        if num_terms <= 0:
            st.error("⚠️ Number of terms must be greater than 0")
        elif num_terms > 1000:
            st.error("⚠️ Number of terms cannot exceed 1000 for performance reasons")
        else:
            try:
                # Generate the arithmetic sequence
                sequence = generate_arithmetic_sequence(first_term, common_difference, num_terms)
                
                # Display results
                st.subheader("Generated Arithmetic Sequence")
                
                # Show sequence summary
                st.info(f"**Sequence Summary:** {num_terms} terms starting from {first_term} with common difference {common_difference}")
                
                # Display the sequence in a formatted way
                if num_terms <= 50:
                    # For smaller sequences, show all terms in a nice format
                    sequence_str = ", ".join([str(term) for term in sequence])
                    st.success(f"**Sequence:** {sequence_str}")
                else:
                    # For larger sequences, show first few, last few, and total
                    first_few = ", ".join([str(term) for term in sequence[:10]])
                    last_few = ", ".join([str(term) for term in sequence[-10:]])
                    st.success(f"**First 10 terms:** {first_few}")
                    st.success(f"**Last 10 terms:** {last_few}")
                    st.info(f"**Total terms generated:** {num_terms}")
                
                # Additional information
                with st.expander("📊 Sequence Details", expanded=False):
                    st.write(f"**First term (a₁):** {sequence[0]}")
                    st.write(f"**Last term (aₙ):** {sequence[-1]}")
                    st.write(f"**Sum of sequence:** {sum(sequence)}")
                    st.write(f"**Range:** {max(sequence) - min(sequence)}")
                    
                    # Show formula for this specific sequence
                    if common_difference >= 0:
                        sign = "+"
                    else:
                        sign = ""
                    st.write(f"**Formula:** aₙ = {first_term} {sign} {common_difference} × (n-1)")
                
                # Option to download sequence as text
                if st.button("📥 Copy Sequence to Clipboard", key="arithmetic_copy"):
                    sequence_text = ", ".join([str(term) for term in sequence])
                    st.text_area(
                        "Sequence (copy this):",
                        value=sequence_text,
                        height=100,
                        key="arithmetic_output"
                    )
                    st.success("Sequence displayed above - you can select and copy it!")
                    
            except Exception as e:
                st.error(f"❌ An error occurred while generating the sequence: {str(e)}")
    
    else:  # Geometric Sequence
        st.markdown("""
        **Geometric Sequence Formula:** aₙ = a₁ × r^(n-1)
        **Sum Formula:** S = a₁ × (1 - r^n) / (1 - r) when r ≠ 1, or S = n × a₁ when r = 1
        - a₁ = first term
        - r = common ratio
        - n = term position
        """)
        
        st.divider()
        
        # Create input section for geometric sequence
        st.subheader("Input Parameters")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            first_term = st.number_input(
                "First Term (a₁)",
                value=1.0,
                step=1.0,
                help="The first term of the geometric sequence"
            )
        
        with col2:
            common_ratio = st.number_input(
                "Common Ratio (r)",
                value=2.0,
                step=0.1,
                help="The constant ratio between consecutive terms"
            )
        
        with col3:
            num_terms = st.number_input(
                "Number of Terms",
                min_value=1,
                max_value=100,
                value=10,
                step=1,
                help="How many terms to generate (max: 100 for geometric sequences)"
            )
        
        st.divider()
        
        # Input validation and sequence generation
        if num_terms <= 0:
            st.error("⚠️ Number of terms must be greater than 0")
        elif num_terms > 100:
            st.error("⚠️ Number of terms cannot exceed 100 for geometric sequences to prevent overflow")
        elif abs(common_ratio) > 10 and num_terms > 20:
            st.warning("⚠️ Large ratio with many terms may produce very large numbers")
        else:
            try:
                # Generate the geometric sequence
                sequence = generate_geometric_sequence(first_term, common_ratio, num_terms)
                
                # Calculate the sum of the geometric series
                series_sum = calculate_geometric_series_sum(first_term, common_ratio, num_terms)
                
                # Display results
                st.subheader("Generated Geometric Sequence")
                
                # Show sequence summary
                st.info(f"**Sequence Summary:** {num_terms} terms starting from {first_term} with common ratio {common_ratio}")
                
                # Display the sequence in a formatted way
                if num_terms <= 20:
                    # For smaller sequences, show all terms in a nice format
                    sequence_str = ", ".join([str(round(term, 6)) for term in sequence])
                    st.success(f"**Sequence:** {sequence_str}")
                else:
                    # For larger sequences, show first few, last few, and total
                    first_few = ", ".join([str(round(term, 6)) for term in sequence[:10]])
                    last_few = ", ".join([str(round(term, 6)) for term in sequence[-5:]])
                    st.success(f"**First 10 terms:** {first_few}")
                    st.success(f"**Last 5 terms:** {last_few}")
                    st.info(f"**Total terms generated:** {num_terms}")
                
                # Show the sum of the geometric series
                st.success(f"**🧮 Sum of Geometric Series:** {round(series_sum, 6)}")
                
                # Additional information
                with st.expander("📊 Sequence Details", expanded=False):
                    st.write(f"**First term (a₁):** {sequence[0]}")
                    st.write(f"**Last term (aₙ):** {round(sequence[-1], 6)}")
                    st.write(f"**Sum of series (calculated):** {round(series_sum, 6)}")
                    st.write(f"**Sum of series (direct sum):** {round(sum(sequence), 6)}")
                    if len(sequence) > 1:
                        st.write(f"**Range:** {round(max(sequence) - min(sequence), 6)}")
                    
                    # Show formula for this specific sequence
                    st.write(f"**Formula:** aₙ = {first_term} × {common_ratio}^(n-1)")
                    
                    # Show sum formula used
                    if common_ratio == 1:
                        st.write(f"**Sum Formula:** S = {num_terms} × {first_term} = {series_sum}")
                    else:
                        st.write(f"**Sum Formula:** S = {first_term} × (1 - {common_ratio}^{num_terms}) / (1 - {common_ratio})")
                
                # Option to download sequence as text
                if st.button("📥 Copy Sequence to Clipboard", key="geometric_copy"):
                    sequence_text = ", ".join([str(round(term, 6)) for term in sequence])
                    st.text_area(
                        "Sequence (copy this):",
                        value=sequence_text,
                        height=100,
                        key="geometric_output"
                    )
                    st.success("Sequence displayed above - you can select and copy it!")
                    
            except Exception as e:
                st.error(f"❌ An error occurred while generating the sequence: {str(e)}")
    
    # Footer with information
    st.divider()
    st.markdown("""
    <div style='text-align: center; color: #666; font-size: 0.9em;'>
    Built with Streamlit | Ready for GitHub deployment
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()