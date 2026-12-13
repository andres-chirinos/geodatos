---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Focos de Calor"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la georreferenciación y la información relevante de focos de calor, en el marco del Plan Director de la Cuenca Río Mizque."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_focoscalor"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_focoscalor)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_focoscalor/metadata.json"
    title: "Metadatos de geonode:focoscalor en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_focoscalor/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Focos de Calor"
    alt_label:
      - "geonode:focoscalor"
      - "geodatosbolivia_mmaya_siarh_2_geonode_focoscalor"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_focoscalor/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 71565
      sha256: "f898a43ba8b204246cc6954774f9b7d01b54f10790942c977957dd90792bdee5"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_focoscalor/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 594398
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_focoscalor/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 76347
      sha256: "2e485d2bbee943e5bdd73defe83571e988c6c9fbf8922f3b8de55ba8f7c08790"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_focoscalor/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_focoscalor/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_focoscalor/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.784, -18.712, -64.121667, -17.51]
---

# Plan Director Cuenca Río Mizque - Focos de Calor

PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la georreferenciación y la información relevante de focos de calor, en el marco del Plan Director de la Cuenca Río Mizque.

## Ficha técnica

- **Capa original:** `geonode:focoscalor`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_focoscalor`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_focoscalor)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1082
- **Extensión WGS84:** `[-65.784, -18.712, -64.121667, -17.51]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_focoscalor/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_focoscalor) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_focoscalor`).
[^metadata]: Metadatos de geonode:focoscalor en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_focoscalor/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_focoscalor/datapackage.json`).
