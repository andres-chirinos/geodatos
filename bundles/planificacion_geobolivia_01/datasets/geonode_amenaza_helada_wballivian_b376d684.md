---
type: "Dataset"
title: "Amenaza helada wballivian"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_wballivian_b376d684"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_wballivian_b376d684)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_helada_wballivian_b376d684/metadata.json"
    title: "Metadatos de geonode:amenaza_helada_wballivian_b376d684 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_helada_wballivian_b376d684/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenaza helada wballivian"
    alt_label:
      - "geonode:amenaza_helada_wballivian_b376d684"
      - "geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_wballivian_b376d684"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_wballivian_b376d684/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 40100
      sha256: "c68f2fd1580c6e95d1ec4cf16b91a3e110402ae7911c3259ac53279cb5262eb9"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_wballivian_b376d684/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 106552
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_wballivian_b376d684/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32482
      sha256: "0bd8cb60c434b7f8cc1f948a670267e6c124c5a0ecaa6f95e8a15d9f100df09b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_helada_wballivian_b376d684/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_helada_wballivian_b376d684/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_helada_wballivian_b376d684/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.290971, -17.170665, -68.140283, -17.062341]
---

# Amenaza helada wballivian

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:amenaza_helada_wballivian_b376d684`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_wballivian_b376d684`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_wballivian_b376d684)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-68.290971, -17.170665, -68.140283, -17.062341]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_helada_wballivian_b376d684/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_wballivian_b376d684) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_wballivian_b376d684`).
[^metadata]: Metadatos de geonode:amenaza_helada_wballivian_b376d684 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_helada_wballivian_b376d684/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_helada_wballivian_b376d684/datapackage.json`).
