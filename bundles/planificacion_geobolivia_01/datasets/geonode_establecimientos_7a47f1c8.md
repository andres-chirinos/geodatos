---
type: "Dataset"
title: "Establecimientos de salud de Bolivia (2012)"
description: "Información geoespacial de la distribución de establecimientos de salud en todo el territorio boliviano, de acuerdo al sistema de salud la cobertura cuenta con información acerca de centros de salud, centros de salud con camas, hospitales de segundo y tercer nivel, institutos especializados y puest…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_establecimientos_7a47f1c8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_establecimientos_7a47f1c8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_establecimientos_7a47f1c8/metadata.json"
    title: "Metadatos de geonode:establecimientos_7a47f1c8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_establecimientos_7a47f1c8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Establecimientos de salud de Bolivia (2012)"
    alt_label:
      - "geonode:establecimientos_7a47f1c8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_establecimientos_7a47f1c8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_establecimientos_7a47f1c8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 143450
      sha256: "fdc9f528a44adcc5742de664d6e89ac5d6fd8262f0f5fb9589e690279f5e5e8e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_establecimientos_7a47f1c8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1047909
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_establecimientos_7a47f1c8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 81953
      sha256: "ad0c690edff8efadaf8a3e87c8b280156ab93074eaa0f3ea2afee519423b20ce"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_establecimientos_7a47f1c8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_establecimientos_7a47f1c8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_establecimientos_7a47f1c8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567, -22.845, -57.710361, -10.014602]
---

# Establecimientos de salud de Bolivia (2012)

Información geoespacial de la distribución de establecimientos de salud en todo el territorio boliviano, de acuerdo al sistema de salud la cobertura cuenta con información acerca de centros de salud, centros de salud con camas, hospitales de segundo y tercer nivel, institutos especializados y puestos de salud. Elaborado por el Ministerio de Salud y deportes con datos actualizados al año 2012.

## Ficha técnica

- **Capa original:** `geonode:establecimientos_7a47f1c8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_establecimientos_7a47f1c8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_establecimientos_7a47f1c8)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2810
- **Extensión WGS84:** `[-69.567, -22.845, -57.710361, -10.014602]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_establecimientos_7a47f1c8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_establecimientos_7a47f1c8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_establecimientos_7a47f1c8`).
[^metadata]: Metadatos de geonode:establecimientos_7a47f1c8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_establecimientos_7a47f1c8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_establecimientos_7a47f1c8/datapackage.json`).
