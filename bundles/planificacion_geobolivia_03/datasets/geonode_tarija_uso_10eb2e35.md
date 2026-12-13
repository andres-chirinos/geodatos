---
type: "Dataset"
title: "Uso actual de la tierra del departamento de Tarija (2006)"
description: "Información geoespacial del uso actual de la tierra a nivel de Bolivia fue elaborado a partir de la información generada por los proyectos de ordenamiento territorial a nivel departamental. Esta información ha sido complementada y enriquecida con el uso de imágenes de satélite Landsat. Publicado po…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tarija_uso_10eb2e35"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_tarija_uso_10eb2e35)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tarija_uso_10eb2e35/metadata.json"
    title: "Metadatos de geonode:tarija_uso_10eb2e35 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tarija_uso_10eb2e35/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Uso actual de la tierra del departamento de Tarija (2006)"
    alt_label:
      - "geonode:tarija_uso_10eb2e35"
      - "geodatosbolivia_planificacion_geobolivia_geonode_tarija_uso_10eb2e35"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tarija_uso_10eb2e35/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1007189
      sha256: "f3bc5674a31aecbd787f679e964de0a702d663addc9c7b48c0d0e5ca6f087ea6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tarija_uso_10eb2e35/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3323084
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tarija_uso_10eb2e35/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 454374
      sha256: "95b21ea1c5a63943630c0bc2db8fa72b6eb6658e81f6e2499610a432454e289c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tarija_uso_10eb2e35/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tarija_uso_10eb2e35/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tarija_uso_10eb2e35/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.419681, -22.918267, -62.256815, -20.884075]
---

# Uso actual de la tierra del departamento de Tarija (2006)

Información geoespacial del uso actual de la tierra a nivel de Bolivia fue elaborado a partir de la información generada por los proyectos de ordenamiento territorial a nivel departamental. Esta información ha sido complementada y enriquecida con el uso de imágenes de satélite Landsat. Publicado por la Unidad de Ordenamiento Territorial dentro del plan departamental de Tarija 2006 - 2025, en el año 2006 a escala 1:100000.

## Ficha técnica

- **Capa original:** `geonode:tarija_uso_10eb2e35`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_tarija_uso_10eb2e35`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tarija_uso_10eb2e35)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 358
- **Extensión WGS84:** `[-65.419681, -22.918267, -62.256815, -20.884075]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tarija_uso_10eb2e35/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_tarija_uso_10eb2e35) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tarija_uso_10eb2e35`).
[^metadata]: Metadatos de geonode:tarija_uso_10eb2e35 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tarija_uso_10eb2e35/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tarija_uso_10eb2e35/datapackage.json`).
