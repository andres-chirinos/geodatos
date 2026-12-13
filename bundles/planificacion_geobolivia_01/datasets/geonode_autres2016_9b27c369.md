---
type: "Dataset"
title: "Autorizaciones Transitorias Especiales, Bolivia (2016)"
description: "Información geoespacial de las superficies otorgadas por la ABT a personas individuales o colectivas para el derecho exclusivo de aprovechamiento de recursos forestales en un área específicamente delimitada de tierras fiscales"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_autres2016_9b27c369"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_autres2016_9b27c369)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_autres2016_9b27c369/metadata.json"
    title: "Metadatos de geonode:autres2016_9b27c369 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_autres2016_9b27c369/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Autorizaciones Transitorias Especiales, Bolivia (2016)"
    alt_label:
      - "geonode:autres2016_9b27c369"
      - "geodatosbolivia_planificacion_geobolivia_geonode_autres2016_9b27c369"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_autres2016_9b27c369/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 62180
      sha256: "04250695552806ee70441a13ac685e5c4b83189ca06b45a7091681d748ea60eb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_autres2016_9b27c369/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 166285
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_autres2016_9b27c369/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45249
      sha256: "cf22bdc5f167deb6bcc2b7a07fb5d87789e1f873815aaef65d9f8aacb50f7e8a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_autres2016_9b27c369/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_autres2016_9b27c369/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_autres2016_9b27c369/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.457785, -22.21489, -57.758788, -9.794181]
---

# Autorizaciones Transitorias Especiales, Bolivia (2016)

Información geoespacial de las superficies otorgadas por la ABT a personas individuales o colectivas para el derecho exclusivo de aprovechamiento de recursos forestales en un área específicamente delimitada de tierras fiscales

## Ficha técnica

- **Capa original:** `geonode:autres2016_9b27c369`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_autres2016_9b27c369`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_autres2016_9b27c369)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 96
- **Extensión WGS84:** `[-69.457785, -22.21489, -57.758788, -9.794181]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_autres2016_9b27c369/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_autres2016_9b27c369) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_autres2016_9b27c369`).
[^metadata]: Metadatos de geonode:autres2016_9b27c369 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_autres2016_9b27c369/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_autres2016_9b27c369/datapackage.json`).
