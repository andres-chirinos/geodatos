---
type: "Dataset"
title: "Unidades hidrográficas de Bolivia Nivel 2"
description: "Delimitación de unidades hidrográficas de Bolivia, tipo cuenca en un sistema jerárquico de nivel 2. En este trabajo se utilizaron técnicas de análisis espacial raster para la delimitación de acuerdo al método Pfafstetter para la división y codificación de unidades hidrográficas. Las mismas que se g…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_2_1a689170"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_2_1a689170)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_2_1a689170/metadata.json"
    title: "Metadatos de geonode:uh_nivel_2_1a689170 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_2_1a689170/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades hidrográficas de Bolivia Nivel 2"
    alt_label:
      - "geonode:uh_nivel_2_1a689170"
      - "geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_2_1a689170"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_2_1a689170/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3726791
      sha256: "85db5bc8477ce902a586826f3f2f5b2005b50a567d109a6178396859034d80fc"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_2_1a689170/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12135683
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_2_1a689170/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 396976
      sha256: "1f1c0a59ee60c421581ca95efcae2f60332dacaeb1e1c5287eca7ad6023d8a58"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_2_1a689170/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_2_1a689170/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_2_1a689170/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.906219, -57.454433, -9.669631]
---

# Unidades hidrográficas de Bolivia Nivel 2

Delimitación de unidades hidrográficas de Bolivia, tipo cuenca en un sistema jerárquico de nivel 2. En este trabajo se utilizaron técnicas de análisis espacial raster para la delimitación de acuerdo al método Pfafstetter para la división y codificación de unidades hidrográficas. Las mismas que se generaron con el uso de sistemas de información geográfica (SIG), modelos digitales de elevación (DEM) y redes de drenaje para la obtención de los watersheds o cuencas. Este proceso comienza con la determinación del río principal, selección de cuatro redes de drenaje de mayor tamaño para la generación de dichas cuencas en formato raster para posteriormente ser convertida en vector. Elaborado por el Viceministerio de Recursos Hídricos y Riego (VRHR) y el Programa de Desarrollo Agropecuario Sustentable (PROAGRO) en el año 2010 a escala 1: 250000

## Ficha técnica

- **Capa original:** `geonode:uh_nivel_2_1a689170`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_2_1a689170`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_2_1a689170)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-69.644412, -22.906219, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_2_1a689170/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_2_1a689170) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_uh_nivel_2_1a689170`).
[^metadata]: Metadatos de geonode:uh_nivel_2_1a689170 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_2_1a689170/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_nivel_2_1a689170/datapackage.json`).
