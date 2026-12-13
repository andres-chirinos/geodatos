---
type: "Dataset"
title: "Plan Director Cuenca Río Grande - Caminos"
description: "PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación de Caminos en la Cuenca del Plan Director del Río Grande."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_caminos_vias"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_caminos_vias)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_caminos_vias/metadata.json"
    title: "Metadatos de geonode:caminos_vias en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_caminos_vias/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Grande - Caminos"
    alt_label:
      - "geonode:caminos_vias"
      - "geodatosbolivia_mmaya_siarh_2_geonode_caminos_vias"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_caminos_vias/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14268036
      sha256: "4b6906525e8750dc5a5e018f9e445e2199502edbba32abe4eecafbf61605c9eb"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_caminos_vias/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 40545359
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_caminos_vias/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3025816
      sha256: "c70af516c8a3e1c7587b7ed52a91a718e4dd1b900f0587691ffc7bb0632c8cd4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_caminos_vias/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_caminos_vias/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_caminos_vias/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.890175, -20.089921, -62.473947, -15.929874]
---

# Plan Director Cuenca Río Grande - Caminos

PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación de Caminos en la Cuenca  del Plan Director del Río Grande.

## Ficha técnica

- **Capa original:** `geonode:caminos_vias`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_caminos_vias`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_caminos_vias)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24152
- **Extensión WGS84:** `[-66.890175, -20.089921, -62.473947, -15.929874]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_caminos_vias/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_caminos_vias) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_caminos_vias`).
[^metadata]: Metadatos de geonode:caminos_vias en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_caminos_vias/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_caminos_vias/datapackage.json`).
