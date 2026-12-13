---
type: "Dataset"
title: "Unidades hidrográficas de Bolivia Nivel 3"
description: "Información geoespacial de la delimitación de unidades hidrográficas de Bolivia, tipo cuenca en un sistema jerárquico de nivel 3. En este trabajo se utilizaron técnicas de análisis espacial raster para la delimitación de acuerdo al método Pfafstetter para la división y codificación de unidades hidr…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_3_b1953925"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_3_b1953925)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_3_b1953925/metadata.json"
    title: "Metadatos de geonode:uh_nivel_3_b1953925 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_3_b1953925/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades hidrográficas de Bolivia Nivel 3"
    alt_label:
      - "geonode:uh_nivel_3_b1953925"
      - "geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_3_b1953925"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_3_b1953925/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10562542
      sha256: "fd26d41a47e8e3a8e36fe7cb93f5cb5f99368e59273f204f1b9a9dc8258e88e8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_3_b1953925/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 33928291
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_3_b1953925/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1443359
      sha256: "a1ce5451b0d14d8d6b4c08d0fcd53c1dd388bfdf1b9912b3a61eb94392093379"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_3_b1953925/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_3_b1953925/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_3_b1953925/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.906219, -57.454433, -9.669631]
---

# Unidades hidrográficas de Bolivia Nivel 3

Información geoespacial de la delimitación de unidades hidrográficas de Bolivia, tipo cuenca en un sistema jerárquico de nivel 3. En este trabajo se utilizaron técnicas de análisis espacial raster para la delimitación de acuerdo al método Pfafstetter para la división y codificación de unidades hidrográficas. Las mismas que se generaron con el uso de sistemas de información geográfica (SIG), modelos digitales de elevación (DEM) y redes de drenaje para la obtención de los watersheds o cuencas. Este proceso comienza con la determinación del río principal, selección de cuatro redes de drenaje de mayor tamaño para la generación de dichas cuencas en formato raster para posteriormente ser convertida en vector. Elaborado por el Viceministerio de Recursos Hídricos y Riego (VRHR) y el Programa de Desarrollo Agropecuario Sustentable (PROAGRO) en el año 2010 a escala 1: 250000.

## Ficha técnica

- **Capa original:** `geonode:uh_nivel_3_b1953925`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_3_b1953925`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_3_b1953925)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 67
- **Extensión WGS84:** `[-69.644412, -22.906219, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_3_b1953925/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_3_b1953925) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_3_b1953925`).
[^metadata]: Metadatos de geonode:uh_nivel_3_b1953925 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_3_b1953925/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_3_b1953925/datapackage.json`).
