---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Corredores Económicos"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion y la información relevante de los corredores economicos, en el marco del Plan Director de la Cuenca Río Mizque."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_corredoresecon"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_corredoresecon)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_corredoresecon/metadata.json"
    title: "Metadatos de geonode:corredoresecon en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_corredoresecon/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Corredores Económicos"
    alt_label:
      - "geonode:corredoresecon"
      - "geodatosbolivia_mmaya_siarh_2_geonode_corredoresecon"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_corredoresecon/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 591706
      sha256: "f8058409c3c681f96559f38b9ddf612fd6922cb87b7fdffe928ca462c7fe8d51"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_corredoresecon/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1099854
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_corredoresecon/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 59843
      sha256: "bd4a7ac725c159b4c4d9214568114e9e119b5edaf03fe9f07e59b63404958eb7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_corredoresecon/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_corredoresecon/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_corredoresecon/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.205427, -19.130918, -63.131658, -17.347648]
---

# Plan Director Cuenca Río Mizque - Corredores Económicos

PDCRM (Plan Director de la Cuenca Río Mizque).  Muestra la ubicacion y la información relevante de los corredores economicos, en el marco del Plan Director de la Cuenca Río  Mizque.

## Ficha técnica

- **Capa original:** `geonode:corredoresecon`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_corredoresecon`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_corredoresecon)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-66.205427, -19.130918, -63.131658, -17.347648]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_corredoresecon/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_corredoresecon) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_corredoresecon`).
[^metadata]: Metadatos de geonode:corredoresecon en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_corredoresecon/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_corredoresecon/datapackage.json`).
