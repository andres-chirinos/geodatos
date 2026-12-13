---
type: "Dataset"
title: "layer_amenaza_de_incendios_yfzbml"
description: "Capa vectorial sinacar:layer_amenaza_de_incendios_yfzbml de Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_amenaza_de_incendios_yfzbml"
    title: "Ítem archivado en Archive.org (geodatosbolivia_inra_sinacar_sinacar_layer_amenaza_de_incendios_yfzbml)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_amenaza_de_incendios_yfzbml/metadata.json"
    title: "Metadatos de sinacar:layer_amenaza_de_incendios_yfzbml en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_amenaza_de_incendios_yfzbml/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_amenaza_de_incendios_yfzbml"
    alt_label:
      - "sinacar:layer_amenaza_de_incendios_yfzbml"
      - "geodatosbolivia_inra_sinacar_sinacar_layer_amenaza_de_incendios_yfzbml"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_amenaza_de_incendios_yfzbml/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 23003350
      sha256: "8a7024239399df1d911535b59ce56def062088ec6f8017222e5779817c798806"
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_amenaza_de_incendios_yfzbml/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 234470752
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_amenaza_de_incendios_yfzbml/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35846140
      sha256: "2117576b91299c1146fb192525a921b0cd7e26c6481acd518ad37562630c128e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_amenaza_de_incendios_yfzbml/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_amenaza_de_incendios_yfzbml/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_amenaza_de_incendios_yfzbml/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# layer_amenaza_de_incendios_yfzbml

Capa vectorial sinacar:layer_amenaza_de_incendios_yfzbml de Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sinacar:layer_amenaza_de_incendios_yfzbml`[^metadata]
- **Fuente:** [Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)](../services/inra_sinacar.md)
- **Ítem Archive.org:** [`geodatosbolivia_inra_sinacar_sinacar_layer_amenaza_de_incendios_yfzbml`](https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_amenaza_de_incendios_yfzbml)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 341596
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_amenaza_de_incendios_yfzbml/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_inra_sinacar_sinacar_layer_amenaza_de_incendios_yfzbml) (`https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_amenaza_de_incendios_yfzbml`).
[^metadata]: Metadatos de sinacar:layer_amenaza_de_incendios_yfzbml en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_amenaza_de_incendios_yfzbml/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_amenaza_de_incendios_yfzbml/datapackage.json`).
