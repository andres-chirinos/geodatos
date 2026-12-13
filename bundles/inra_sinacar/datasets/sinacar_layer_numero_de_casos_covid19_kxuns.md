---
type: "Dataset"
title: "layer_numero_de_casos_covid19_kxuns"
description: "Capa vectorial sinacar:layer_numero_de_casos_covid19_kxuns de Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_numero_de_casos_covid19_kxuns"
    title: "Ítem archivado en Archive.org (geodatosbolivia_inra_sinacar_sinacar_layer_numero_de_casos_covid19_kxuns)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_numero_de_casos_covid19_kxuns/metadata.json"
    title: "Metadatos de sinacar:layer_numero_de_casos_covid19_kxuns en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_numero_de_casos_covid19_kxuns/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_numero_de_casos_covid19_kxuns"
    alt_label:
      - "sinacar:layer_numero_de_casos_covid19_kxuns"
      - "geodatosbolivia_inra_sinacar_sinacar_layer_numero_de_casos_covid19_kxuns"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_numero_de_casos_covid19_kxuns/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8103271
      sha256: "ad216788ffde3313f79dd3ad7fc6c8b5570fd7a56c39e23a1b55df94b4387c8b"
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_numero_de_casos_covid19_kxuns/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27125611
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_numero_de_casos_covid19_kxuns/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2051875
      sha256: "d533c507e611d2fd9eeae609c125eeaab3a51cca8259b51daa4777726020a85f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_numero_de_casos_covid19_kxuns/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_numero_de_casos_covid19_kxuns/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_numero_de_casos_covid19_kxuns/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# layer_numero_de_casos_covid19_kxuns

Capa vectorial sinacar:layer_numero_de_casos_covid19_kxuns de Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sinacar:layer_numero_de_casos_covid19_kxuns`[^metadata]
- **Fuente:** [Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)](../services/inra_sinacar.md)
- **Ítem Archive.org:** [`geodatosbolivia_inra_sinacar_sinacar_layer_numero_de_casos_covid19_kxuns`](https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_numero_de_casos_covid19_kxuns)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 342
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_numero_de_casos_covid19_kxuns/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_inra_sinacar_sinacar_layer_numero_de_casos_covid19_kxuns) (`https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_numero_de_casos_covid19_kxuns`).
[^metadata]: Metadatos de sinacar:layer_numero_de_casos_covid19_kxuns en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_numero_de_casos_covid19_kxuns/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_numero_de_casos_covid19_kxuns/datapackage.json`).
