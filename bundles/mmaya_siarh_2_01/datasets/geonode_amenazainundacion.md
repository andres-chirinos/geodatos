---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Amenaza Inundación"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la georreferenciación y la información relevante de las zonas con riesgo de inundacion, en el marco del Plan Director de la Cuenca Río Mizque."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_amenazainundacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_amenazainundacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_amenazainundacion/metadata.json"
    title: "Metadatos de geonode:amenazainundacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_amenazainundacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Amenaza Inundación"
    alt_label:
      - "geonode:amenazainundacion"
      - "geodatosbolivia_mmaya_siarh_2_geonode_amenazainundacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_amenazainundacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 21347
      sha256: "f8aab06e1e0d22cab43ba251693ec373b9c48eef08df93dd8484ec8a93b1440d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_amenazainundacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 43766
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_amenazainundacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 29821
      sha256: "8bce780c9929b1e93624a804c87915196ae0f78a67047c5f608e5725ad77cefc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_amenazainundacion/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_amenazainundacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_amenazainundacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.446095, -18.290848, -64.37563, -17.550314]
---

# Plan Director Cuenca Río Mizque - Amenaza Inundación

PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la georreferenciación y la información relevante de las zonas con riesgo de inundacion, en el marco del Plan Director de la Cuenca Río Mizque.

## Ficha técnica

- **Capa original:** `geonode:amenazainundacion`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_amenazainundacion`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_amenazainundacion)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.446095, -18.290848, -64.37563, -17.550314]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_amenazainundacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_amenazainundacion) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_amenazainundacion`).
[^metadata]: Metadatos de geonode:amenazainundacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_amenazainundacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_amenazainundacion/datapackage.json`).
