---
type: "Dataset"
title: "layer_amenaza_de_sequia_nsjdr"
description: "Capa vectorial sinacar:layer_amenaza_de_sequia_nsjdr de Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "inra_sinacar"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_amenaza_de_sequia_nsjdr"
    title: "Ítem archivado en Archive.org (geodatosbolivia_inra_sinacar_sinacar_layer_amenaza_de_sequia_nsjdr)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_amenaza_de_sequia_nsjdr/metadata.json"
    title: "Metadatos de sinacar:layer_amenaza_de_sequia_nsjdr en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_amenaza_de_sequia_nsjdr/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_amenaza_de_sequia_nsjdr"
    alt_label:
      - "sinacar:layer_amenaza_de_sequia_nsjdr"
      - "geodatosbolivia_inra_sinacar_sinacar_layer_amenaza_de_sequia_nsjdr"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_amenaza_de_sequia_nsjdr/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7297868
      sha256: "744ab98b18488f073bd9c7270ccd624173a72f4a22f483cf4a036d8bc13b6875"
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_amenaza_de_sequia_nsjdr/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25590740
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_amenaza_de_sequia_nsjdr/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1895846
      sha256: "ed8963f544d90b83573f29f524b8a82b99a14ac90589218b7d886c887034498a"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/inra_sinacar.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_amenaza_de_sequia_nsjdr/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_amenaza_de_sequia_nsjdr/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_amenaza_de_sequia_nsjdr/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.061, -22.913, -57.533, -9.683]
---

# layer_amenaza_de_sequia_nsjdr

Capa vectorial sinacar:layer_amenaza_de_sequia_nsjdr de Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sinacar:layer_amenaza_de_sequia_nsjdr`[^metadata]
- **Fuente:** [Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)](../services/inra_sinacar.md)
- **Ítem Archive.org:** [`geodatosbolivia_inra_sinacar_sinacar_layer_amenaza_de_sequia_nsjdr`](https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_amenaza_de_sequia_nsjdr)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1110
- **Extensión WGS84:** `[-70.061, -22.913, -57.533, -9.683]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_amenaza_de_sequia_nsjdr/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_inra_sinacar_sinacar_layer_amenaza_de_sequia_nsjdr) (`https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_amenaza_de_sequia_nsjdr`).
[^metadata]: Metadatos de sinacar:layer_amenaza_de_sequia_nsjdr en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_amenaza_de_sequia_nsjdr/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_amenaza_de_sequia_nsjdr/datapackage.json`).
