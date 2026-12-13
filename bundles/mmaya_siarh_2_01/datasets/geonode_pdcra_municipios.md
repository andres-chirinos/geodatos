---
type: "Dataset"
title: "Plan Director Cuenca Río Azero - Municipios"
description: "PDCRA (Plan Director de la Cuenca Río Azero). Muestra la georreferenciación y la información relevante de los municipios en el marco del Plan Director de la Cuenca del Río Azero."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcra_municipios"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcra_municipios)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcra_municipios/metadata.json"
    title: "Metadatos de geonode:pdcra_municipios en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcra_municipios/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Azero - Municipios"
    alt_label:
      - "geonode:pdcra_municipios"
      - "geodatosbolivia_mmaya_siarh_2_geonode_pdcra_municipios"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcra_municipios/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 202848
      sha256: "34f5772dd5ed6a62d14767414775f41bfe569de166fddf53c33c125d5d6dc95f"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcra_municipios/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 517817
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcra_municipios/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 65260
      sha256: "1d989bde7f7d828f3c9eac5f512cef9f56ac2333262d0b8e910d3060c4e38468"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcra_municipios/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcra_municipios/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcra_municipios/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.879914, -21.003653, -63.657603, -18.614996]
---

# Plan Director Cuenca Río Azero - Municipios

PDCRA (Plan Director de la Cuenca Río Azero). Muestra la georreferenciación y la información relevante de los municipios en el marco del Plan Director de la Cuenca del Río Azero.

## Ficha técnica

- **Capa original:** `geonode:pdcra_municipios`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_pdcra_municipios`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcra_municipios)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-64.879914, -21.003653, -63.657603, -18.614996]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcra_municipios/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcra_municipios) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcra_municipios`).
[^metadata]: Metadatos de geonode:pdcra_municipios en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcra_municipios/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcra_municipios/datapackage.json`).
