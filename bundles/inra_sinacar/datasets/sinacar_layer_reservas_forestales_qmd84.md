---
type: "Dataset"
title: "layer__reservas_forestales_qmd84"
description: "Capa vectorial sinacar:layer__reservas_forestales_qmd84 de Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_reservas_forestales_qmd84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_inra_sinacar_sinacar_layer_reservas_forestales_qmd84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_reservas_forestales_qmd84/metadata.json"
    title: "Metadatos de sinacar:layer__reservas_forestales_qmd84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_reservas_forestales_qmd84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer__reservas_forestales_qmd84"
    alt_label:
      - "sinacar:layer__reservas_forestales_qmd84"
      - "geodatosbolivia_inra_sinacar_sinacar_layer_reservas_forestales_qmd84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_reservas_forestales_qmd84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 790823
      sha256: "8c426593a821c92220da0f388a0a77f5965303a802af16bf99aefd3aa4524752"
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_reservas_forestales_qmd84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2344497
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_reservas_forestales_qmd84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 119774
      sha256: "52c0dfab68be40104529e6b4d71c332b68e454319677f3121377dd9997367d24"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_reservas_forestales_qmd84/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_reservas_forestales_qmd84/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_reservas_forestales_qmd84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.068167, -22.630181, -60.639638, -11.856728]
---

# layer__reservas_forestales_qmd84

Capa vectorial sinacar:layer__reservas_forestales_qmd84 de Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sinacar:layer__reservas_forestales_qmd84`[^metadata]
- **Fuente:** [Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)](../services/inra_sinacar.md)
- **Ítem Archive.org:** [`geodatosbolivia_inra_sinacar_sinacar_layer_reservas_forestales_qmd84`](https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_reservas_forestales_qmd84)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 54
- **Extensión WGS84:** `[-69.068167, -22.630181, -60.639638, -11.856728]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_reservas_forestales_qmd84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_inra_sinacar_sinacar_layer_reservas_forestales_qmd84) (`https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_reservas_forestales_qmd84`).
[^metadata]: Metadatos de sinacar:layer__reservas_forestales_qmd84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_reservas_forestales_qmd84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_reservas_forestales_qmd84/datapackage.json`).
