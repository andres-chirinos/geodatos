---
type: "Dataset"
title: "Regiones del Departamento de La Paz, Bolivia (2018)"
description: "Información geoespacial de las 7 regiones geográficas del Departamento de La Paz que son: Amazonia, Valles del Norte, Valle del Sur, Yungas, Metropolitana, Altiplano Norte y Altiplano Sur. Estas regiones geográficas presentan características específicas; en cultura, economía, relieve, clima, políti…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lpz_region_2018_ed857b7b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lpz_region_2018_ed857b7b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lpz_region_2018_ed857b7b/metadata.json"
    title: "Metadatos de geonode:lpz_region_2018_ed857b7b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lpz_region_2018_ed857b7b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Regiones del Departamento de La Paz, Bolivia (2018)"
    alt_label:
      - "geonode:lpz_region_2018_ed857b7b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lpz_region_2018_ed857b7b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lpz_region_2018_ed857b7b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 839033
      sha256: "190921165d8e45f9c329c64bfe0be079379c6190f281da72fbdab90de6e6129c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lpz_region_2018_ed857b7b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2499140
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lpz_region_2018_ed857b7b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 129138
      sha256: "5e2f2dbc70c0b609e5d06d29bc096f82a78479388abf1609ccfde91b018142db"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lpz_region_2018_ed857b7b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lpz_region_2018_ed857b7b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lpz_region_2018_ed857b7b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -18.046856, -66.732113, -11.849681]
---

# Regiones del Departamento de La Paz, Bolivia (2018)

Información geoespacial de las 7 regiones geográficas del Departamento de La Paz que son: Amazonia, Valles del Norte, Valle del Sur, Yungas, Metropolitana, Altiplano Norte y Altiplano Sur. Estas regiones geográficas presentan características específicas; en cultura, economía, relieve, clima, política y factores ambientales con sus diferentes especies de flora y fauna. Dato obtenido del Instituto Departamental de Estadística del Gobierno Autónomo Departamental de La Paz, actualizado a junio del 2018.

## Ficha técnica

- **Capa original:** `geonode:lpz_region_2018_ed857b7b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lpz_region_2018_ed857b7b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lpz_region_2018_ed857b7b)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-69.645246, -18.046856, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lpz_region_2018_ed857b7b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lpz_region_2018_ed857b7b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lpz_region_2018_ed857b7b`).
[^metadata]: Metadatos de geonode:lpz_region_2018_ed857b7b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lpz_region_2018_ed857b7b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lpz_region_2018_ed857b7b/datapackage.json`).
