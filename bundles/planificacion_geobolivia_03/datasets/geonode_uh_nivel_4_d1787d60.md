---
type: "Dataset"
title: "Unidades hidrográficas de Bolivia Nivel 4"
description: "Delimitación de unidades hidrográficas de Bolivia, tipo cuenca en un sistema jerárquico de nivel 4 (menor orden). En este trabajo se utilizaron técnicas de análisis espacial raster para la delimitación de acuerdo al método Pfafstetter para la división y codificación de unidades hidrográficas. Las m…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_4_d1787d60"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_4_d1787d60)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_4_d1787d60/metadata.json"
    title: "Metadatos de geonode:uh_nivel_4_d1787d60 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_4_d1787d60/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades hidrográficas de Bolivia Nivel 4"
    alt_label:
      - "geonode:uh_nivel_4_d1787d60"
      - "geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_4_d1787d60"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_4_d1787d60/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 30427702
      sha256: "6604b62fdf1a141060a30dc293511ff3643b65767e4c18b9c49809e616737762"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_4_d1787d60/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 95047746
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_4_d1787d60/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5020989
      sha256: "6148a7b9733d22e005da7127d2536778ae2d495963988cf625ac1aafe2fb9144"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_4_d1787d60/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_4_d1787d60/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_4_d1787d60/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.906219, -57.454433, -9.669631]
---

# Unidades hidrográficas de Bolivia Nivel 4

Delimitación de unidades hidrográficas de Bolivia, tipo cuenca en un sistema jerárquico de nivel 4 (menor orden). En este trabajo se utilizaron técnicas de análisis espacial raster para la delimitación de acuerdo al método Pfafstetter para la división y codificación de unidades hidrográficas. Las mismas que se generaron con el uso de sistemas de información geográfica (SIG), modelos digitales de elevación (DEM) y redes de drenaje para la obtención de los watersheds o cuencas. Este proceso comienza con la determinación del río principal, selección de cuatro redes de drenaje de mayor tamaño para la generación de dichas cuencas en formato raster para posteriormente ser convertida en vector. Elaborado por el Viceministerio de Recursos Hídricos y Riego (VRHR) y el Programa de Desarrollo Agropecuario Sustentable (PROAGRO) en el año 2010 a escala 1: 250000.

## Ficha técnica

- **Capa original:** `geonode:uh_nivel_4_d1787d60`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_4_d1787d60`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_4_d1787d60)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 329
- **Extensión WGS84:** `[-69.644412, -22.906219, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_4_d1787d60/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_4_d1787d60) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_4_d1787d60`).
[^metadata]: Metadatos de geonode:uh_nivel_4_d1787d60 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_4_d1787d60/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_4_d1787d60/datapackage.json`).
