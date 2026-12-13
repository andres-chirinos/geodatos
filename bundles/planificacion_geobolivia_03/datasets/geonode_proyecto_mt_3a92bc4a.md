---
type: "Dataset"
title: "Proyecto red eléctrica de media tensión (2012)"
description: "Información geoespacial de la distribución de líneas de media tensión (entre 1,599 y 2500 voltios) implementadas en base al Proyecto Red Eléctrica de Media Tensión ejecutado por la Autoridad de fiscalización y control de electricidad (AE) en el año 2012, los datos se presentan a escala 1:4500000."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyecto_mt_3a92bc4a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_proyecto_mt_3a92bc4a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_mt_3a92bc4a/metadata.json"
    title: "Metadatos de geonode:proyecto_mt_3a92bc4a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_mt_3a92bc4a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyecto red eléctrica de media tensión (2012)"
    alt_label:
      - "geonode:proyecto_mt_3a92bc4a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_proyecto_mt_3a92bc4a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyecto_mt_3a92bc4a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6622
      sha256: "dc75fe52a21aeefa5c86a6dddceb234d1ee2cccfd6986e482c82651a6424165b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyecto_mt_3a92bc4a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8735
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyecto_mt_3a92bc4a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22723
      sha256: "dc9e9fca64c4341f3c8c9533258148a5a0833cce33a5cab8260ca26612dcbed2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_mt_3a92bc4a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_mt_3a92bc4a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_mt_3a92bc4a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.664728, -14.999205, -63.696372, -11.047805]
---

# Proyecto red eléctrica de media tensión (2012)

Información geoespacial de la distribución de líneas de media tensión (entre 1,599 y 2500 voltios) implementadas en base al Proyecto Red Eléctrica de Media Tensión ejecutado por la Autoridad de fiscalización y control de electricidad (AE) en el año 2012, los datos se presentan a escala 1:4500000.

## Ficha técnica

- **Capa original:** `geonode:proyecto_mt_3a92bc4a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_proyecto_mt_3a92bc4a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyecto_mt_3a92bc4a)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-68.664728, -14.999205, -63.696372, -11.047805]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_mt_3a92bc4a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_proyecto_mt_3a92bc4a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyecto_mt_3a92bc4a`).
[^metadata]: Metadatos de geonode:proyecto_mt_3a92bc4a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_mt_3a92bc4a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_mt_3a92bc4a/datapackage.json`).
