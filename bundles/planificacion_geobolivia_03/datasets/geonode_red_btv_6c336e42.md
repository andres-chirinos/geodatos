---
type: "Dataset"
title: "Localización a nivel nacional de antenas de comunicación de Bolivia TV (2015)"
description: "Información geoespacial de la ubicación de antenas de comunicación de Bolivia TV en territorio nacional, institución orientada a la producción y difusión de contenido plural y noticioso en beneficio social para los bolivianos y bolivianas. Elaborado por Bolivia TV en base a la georreferenciación de…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_btv_6c336e42"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_red_btv_6c336e42)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_btv_6c336e42/metadata.json"
    title: "Metadatos de geonode:red_btv_6c336e42 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_btv_6c336e42/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización a nivel nacional de antenas de comunicación de Bolivia TV (2015)"
    alt_label:
      - "geonode:red_btv_6c336e42"
      - "geodatosbolivia_planificacion_geobolivia_geonode_red_btv_6c336e42"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_btv_6c336e42/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11063
      sha256: "e233ad2893865d56b0251efc28869794fbde71b68658985aff623cd340b15300"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_btv_6c336e42/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 33839
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_btv_6c336e42/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24959
      sha256: "dd0d156b4b8ab882410e7a2ffd090e06004ec871d20e94171a5eef38ba3746ca"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_btv_6c336e42/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_btv_6c336e42/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_btv_6c336e42/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.446417, -22.728352, -57.708964, -10.38933]
---

# Localización a nivel nacional de antenas de comunicación de Bolivia TV (2015)

Información geoespacial de la ubicación de antenas de comunicación de Bolivia TV en territorio nacional, institución orientada a la producción y difusión de contenido plural y noticioso en beneficio social para los bolivianos y bolivianas. Elaborado por Bolivia TV en base a la georreferenciación de puntos con GPS en el año 2015.

## Ficha técnica

- **Capa original:** `geonode:red_btv_6c336e42`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_red_btv_6c336e42`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_btv_6c336e42)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 165
- **Extensión WGS84:** `[-69.446417, -22.728352, -57.708964, -10.38933]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_btv_6c336e42/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_red_btv_6c336e42) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_btv_6c336e42`).
[^metadata]: Metadatos de geonode:red_btv_6c336e42 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_btv_6c336e42/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_btv_6c336e42/datapackage.json`).
