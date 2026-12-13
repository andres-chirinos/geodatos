---
type: "Dataset"
title: "Pob ovinos"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pob_ovinos_cd57120f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pob_ovinos_cd57120f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_ovinos_cd57120f/metadata.json"
    title: "Metadatos de geonode:pob_ovinos_cd57120f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_ovinos_cd57120f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Pob ovinos"
    alt_label:
      - "geonode:pob_ovinos_cd57120f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_pob_ovinos_cd57120f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pob_ovinos_cd57120f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7124139
      sha256: "1a4c2ec2f479b930d7f55ff81cf0f7cc733bed367a49700baeef8fc8e586bc1f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pob_ovinos_cd57120f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22291133
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pob_ovinos_cd57120f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1207129
      sha256: "b8ad88775e782e3a2942286693f9e03396831cd2f8eb0630073f2610258b1c5c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_ovinos_cd57120f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_ovinos_cd57120f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_ovinos_cd57120f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644895, -22.906565, -57.636926, -9.669644]
---

# Pob ovinos

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:pob_ovinos_cd57120f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_pob_ovinos_cd57120f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pob_ovinos_cd57120f)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 305
- **Extensión WGS84:** `[-69.644895, -22.906565, -57.636926, -9.669644]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_ovinos_cd57120f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pob_ovinos_cd57120f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pob_ovinos_cd57120f`).
[^metadata]: Metadatos de geonode:pob_ovinos_cd57120f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_ovinos_cd57120f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_ovinos_cd57120f/datapackage.json`).
