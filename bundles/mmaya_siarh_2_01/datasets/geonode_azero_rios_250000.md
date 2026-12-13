---
type: "Dataset"
title: "PlanDirector Cuenca Río Azero -Ríos 1:250.000 (IGM)"
description: "PDCRA (Plan Director de la Cuenca Río Azero). Muestra la georreferenciación y la información relevante de los ríos escala 1:250.000 en el marco del Plan Director de la Cuenca del Rio Azero."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_250000"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_250000)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_250000/metadata.json"
    title: "Metadatos de geonode:azero_rios_250000 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_250000/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PlanDirector Cuenca Río Azero -Ríos 1:250.000 (IGM)"
    alt_label:
      - "geonode:azero_rios_250000"
      - "geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_250000"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_250000/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 91567
      sha256: "ccb3c2e435c5564e67bfe80fd38cc614e788e9a25e96b0cf3aeda03226413094"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_250000/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 235060
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_250000/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 62823
      sha256: "97e133e94b18bd756074c73ebaa3ec8d4addc174ceeb4024d204acfc6eb6b5a0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_250000/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_250000/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_250000/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.649251, -20.030466, -63.934241, -19.020501]
---

# PlanDirector Cuenca Río Azero -Ríos 1:250.000 (IGM)

PDCRA (Plan Director de la Cuenca Río Azero). Muestra la georreferenciación y la información relevante de los ríos escala 1:250.000 en el marco del Plan Director de la Cuenca del Rio Azero.

## Ficha técnica

- **Capa original:** `geonode:azero_rios_250000`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_250000`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_250000)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 44
- **Extensión WGS84:** `[-64.649251, -20.030466, -63.934241, -19.020501]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_250000/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_250000) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_250000`).
[^metadata]: Metadatos de geonode:azero_rios_250000 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_250000/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_250000/datapackage.json`).
