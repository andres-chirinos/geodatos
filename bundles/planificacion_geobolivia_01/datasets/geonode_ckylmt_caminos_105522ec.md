---
type: "Dataset"
title: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Caminos, Bolivia"
description: "Información geoespacial de los caminos en el área de intervención de la Cuenca Katari y Lago Menor del Titicaca, información actualizada en base a imágenes Bing Maps del año 2016. los tipos de via son: Tierra (transitable todo el año) y Asfaltado (una y doble vía) y las clases de vía: Primaria, Sec…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_caminos_105522ec"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_caminos_105522ec)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_caminos_105522ec/metadata.json"
    title: "Metadatos de geonode:ckylmt_caminos_105522ec en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_caminos_105522ec/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Caminos, Bolivia"
    alt_label:
      - "geonode:ckylmt_caminos_105522ec"
      - "geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_caminos_105522ec"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_caminos_105522ec/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 962694
      sha256: "abff12738295724e2ae795252b088127e1ff492f5c49c40bc76d6a07bf25c087"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_caminos_105522ec/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2171389
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_caminos_105522ec/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 187479
      sha256: "af570a2be8469b4efeb3d642488059485f6ccd4de1bbbff266fd81f9082e3b34"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_caminos_105522ec/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_caminos_105522ec/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_caminos_105522ec/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.205283, -17.05394, -68.066349, -15.988065]
---

# Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Caminos, Bolivia

Información geoespacial de los caminos en el área de intervención de la Cuenca Katari y Lago Menor del Titicaca, información actualizada en base a imágenes Bing Maps del año 2016. los tipos de via son: Tierra (transitable todo el año) y Asfaltado (una y doble vía) y las clases de vía: Primaria, Secundaria y Terciaria. Dato del Viceministerio de Recursos Hídricos y Riego a julio del 2017.

## Ficha técnica

- **Capa original:** `geonode:ckylmt_caminos_105522ec`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_caminos_105522ec`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_caminos_105522ec)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 812
- **Extensión WGS84:** `[-69.205283, -17.05394, -68.066349, -15.988065]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_caminos_105522ec/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_caminos_105522ec) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_caminos_105522ec`).
[^metadata]: Metadatos de geonode:ckylmt_caminos_105522ec en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_caminos_105522ec/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_caminos_105522ec/datapackage.json`).
