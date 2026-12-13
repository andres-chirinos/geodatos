---
type: "Dataset"
title: "Inscripción de nacimiento, Bolivia - 2017"
description: "Cobertura geográfica de la inscripción de nacimiento de la gestión 2017, elaborado por el Órgano Electoral Plurinacional (OEP)."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_inscripcion_nacimiento_oep2017_4ffc77b0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_inscripcion_nacimiento_oep2017_4ffc77b0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_inscripcion_nacimiento_oep2017_4ffc77b0/metadata.json"
    title: "Metadatos de geonode:inscripcion_nacimiento_oep2017_4ffc77b0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_inscripcion_nacimiento_oep2017_4ffc77b0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Inscripción de nacimiento, Bolivia - 2017"
    alt_label:
      - "geonode:inscripcion_nacimiento_oep2017_4ffc77b0"
      - "geodatosbolivia_planificacion_geobolivia_geonode_inscripcion_nacimiento_oep2017_4ffc77b0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_inscripcion_nacimiento_oep2017_4ffc77b0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1759344
      sha256: "e809aed98b75388af7e69f8b3b46ca4d1b85991e1d138e89c7f0b9b3df71f1ce"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_inscripcion_nacimiento_oep2017_4ffc77b0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4918783
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_inscripcion_nacimiento_oep2017_4ffc77b0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 191225
      sha256: "49eadfc640f984088ff028ed99d0c1c80b9cc75a1482a9d7ed8cd8593cdea42f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_inscripcion_nacimiento_oep2017_4ffc77b0/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_inscripcion_nacimiento_oep2017_4ffc77b0/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_inscripcion_nacimiento_oep2017_4ffc77b0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Inscripción de nacimiento, Bolivia - 2017

Cobertura geográfica de la inscripción de nacimiento de la gestión 2017, elaborado por el Órgano Electoral Plurinacional (OEP).

## Ficha técnica

- **Capa original:** `geonode:inscripcion_nacimiento_oep2017_4ffc77b0`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_inscripcion_nacimiento_oep2017_4ffc77b0`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_inscripcion_nacimiento_oep2017_4ffc77b0)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_inscripcion_nacimiento_oep2017_4ffc77b0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_inscripcion_nacimiento_oep2017_4ffc77b0) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_inscripcion_nacimiento_oep2017_4ffc77b0`).
[^metadata]: Metadatos de geonode:inscripcion_nacimiento_oep2017_4ffc77b0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_inscripcion_nacimiento_oep2017_4ffc77b0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_inscripcion_nacimiento_oep2017_4ffc77b0/datapackage.json`).
