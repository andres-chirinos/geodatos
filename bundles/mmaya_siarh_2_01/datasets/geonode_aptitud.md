---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita – Aptitud de Uso de la Tierra"
description: "PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la información relevante de Aptitud de Uso de la Tierra en la cuenca en el marco del Plan Director de la Cuenca del Río Cotagaita. - Uso agrícola extensivo - Uso ganadero extensivo - Uso agropecuario extensivo - Protección con uso ganadero…"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aptitud"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_aptitud)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitud/metadata.json"
    title: "Metadatos de geonode:aptitud en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitud/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita – Aptitud de Uso de la Tierra"
    alt_label:
      - "geonode:aptitud"
      - "geodatosbolivia_mmaya_siarh_2_geonode_aptitud"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aptitud/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 360999
      sha256: "35a77b97e8fa6472ce35e8fe2ceb9aa78871cd24bad3747124de60036c340484"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aptitud/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 795304
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aptitud/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 165117
      sha256: "ac46a8bbd1dc225f9c48a2b1b39ae3e0f07f91226252bc28af288d1fd2fb4288"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitud/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitud/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitud/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.370477, -21.375014, -65.415501, -20.294419]
---

# Plan Director Cuenca Río Cotagaita – Aptitud de Uso de la Tierra

PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la información relevante de Aptitud de Uso de la Tierra en la cuenca en el marco del Plan Director de la Cuenca del Río Cotagaita.
-  Uso agrícola extensivo
- Uso ganadero extensivo
- Uso agropecuario extensivo 
- Protección con uso ganadero extensivo limitad
- Protección con uso ganadero extensivo limitado
- Protección con uso agropecuario extensivo limitado
- Protección

## Ficha técnica

- **Capa original:** `geonode:aptitud`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_aptitud`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aptitud)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 25
- **Extensión WGS84:** `[-66.370477, -21.375014, -65.415501, -20.294419]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitud/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_aptitud) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aptitud`).
[^metadata]: Metadatos de geonode:aptitud en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitud/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitud/datapackage.json`).
