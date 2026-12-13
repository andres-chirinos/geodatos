---
type: "Dataset"
title: "Unidades hidrográficas de Bolivia Nivel 1"
description: "Información geoespacial de las unidades hidrográficas de Bolivia, tipo cuenca en un sistema jerárquico de nivel 1. En este trabajo se utilizaron técnicas de análisis espacial raster para la delimitación de acuerdo al método Pfafstetter para la división y codificación de unidades hidrográficas. Las…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_1_fc848042"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_1_fc848042)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_1_fc848042/metadata.json"
    title: "Metadatos de geonode:uh_nivel_1_fc848042 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_1_fc848042/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades hidrográficas de Bolivia Nivel 1"
    alt_label:
      - "geonode:uh_nivel_1_fc848042"
      - "geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_1_fc848042"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_1_fc848042/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2638490
      sha256: "48a848aa73c46e3c4e79ab78c5c69daf8bd63e5de15e6802ef54f4180cc2b7b6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_1_fc848042/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8347332
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_1_fc848042/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 310620
      sha256: "fa79017d635ce9452478e1bd54a09b439c64de3d91488e0380f09f25468c4033"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_1_fc848042/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_1_fc848042/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_1_fc848042/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.906219, -57.454433, -9.669631]
---

# Unidades hidrográficas de Bolivia Nivel 1

Información geoespacial de las unidades hidrográficas de Bolivia, tipo cuenca en un sistema jerárquico de nivel 1. En este trabajo se utilizaron técnicas de análisis espacial raster para la delimitación de acuerdo al método Pfafstetter para la división y codificación de unidades hidrográficas. Las mismas que se generaron con el uso de sistemas de información geográfica (SIG), modelos digitales de elevación (DEM) y redes de drenaje para la obtención de los watersheds o cuencas. Este proceso comienza con la determinación del río principal, selección de cuatro redes de drenaje de mayor tamaño para la generación de dichas cuencas en formato raster para posteriormente ser convertida en vector. Elaborado por el Viceministerio de Recursos Hídricos y Riego (VRHR) y el Programa de Desarrollo Agropecuario Sustentable (PROAGRO) en el año 2010 a escala 1: 250000.

## Ficha técnica

- **Capa original:** `geonode:uh_nivel_1_fc848042`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_1_fc848042`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_1_fc848042)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-69.644412, -22.906219, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_1_fc848042/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_1_fc848042) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_1_fc848042`).
[^metadata]: Metadatos de geonode:uh_nivel_1_fc848042 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_1_fc848042/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_1_fc848042/datapackage.json`).
