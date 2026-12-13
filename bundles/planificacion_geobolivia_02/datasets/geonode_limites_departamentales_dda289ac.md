---
type: "Dataset"
title: "Límites departamentales de Bolivia"
description: "Información geoespacial de las divisiones territoriales contempladas como límites departamentales, unidades político-administrativas del territorio boliviano que de acuerdo a la Constitución Política del Estado poseen ineludiblemente, continuidad territorial. Información de carácter referencial gen…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_limites_departamentales_dda289ac"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_limites_departamentales_dda289ac)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_departamentales_dda289ac/metadata.json"
    title: "Metadatos de geonode:limites_departamentales_dda289ac en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_departamentales_dda289ac/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Límites departamentales de Bolivia"
    alt_label:
      - "geonode:limites_departamentales_dda289ac"
      - "geodatosbolivia_planificacion_geobolivia_geonode_limites_departamentales_dda289ac"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_limites_departamentales_dda289ac/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1728507
      sha256: "32f64a3095490490c44656a8dcc0b84f1e0eee032a96ab0926b1712f32c8cc68"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_limites_departamentales_dda289ac/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5068463
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_limites_departamentales_dda289ac/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 206781
      sha256: "02e9e1c71ff8215a262f716ee9ecfa41b3b2504665cc5f62255a28bc6575c549"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_departamentales_dda289ac/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_departamentales_dda289ac/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_departamentales_dda289ac/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644825, -22.906568, -57.454433, -9.669631]
---

# Límites departamentales de Bolivia

Información geoespacial de las divisiones territoriales contempladas como límites departamentales, unidades político-administrativas del territorio boliviano que de acuerdo a la Constitución Política del Estado poseen ineludiblemente, continuidad territorial. Información de carácter referencial generada por el Ministerio de Desarrollo Sostenible en el año 2004 y posteriormente publicado por la Unidad Técnica Nacional de Información de la Tierra (SUNIT).

## Ficha técnica

- **Capa original:** `geonode:limites_departamentales_dda289ac`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_limites_departamentales_dda289ac`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_limites_departamentales_dda289ac)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.644825, -22.906568, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_departamentales_dda289ac/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_limites_departamentales_dda289ac) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_limites_departamentales_dda289ac`).
[^metadata]: Metadatos de geonode:limites_departamentales_dda289ac en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_departamentales_dda289ac/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_departamentales_dda289ac/datapackage.json`).
