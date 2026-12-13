---
type: "Dataset"
title: "Localización de las oficinas del Servicio General de Identificación Personal (SEGIP)"
description: "Información geoespacial de la distribución y localización de las oficinas del Servicio General de Identificación Personal (SEGIP), institución facultada por Ley para emitir Cédula de Identidad y licencias para conducir del Servicio General de Licencias para Conducir (SEGELIC) en todo lo largo y anc…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oficinas_segip2014_ac0f8983"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_oficinas_segip2014_ac0f8983)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_segip2014_ac0f8983/metadata.json"
    title: "Metadatos de geonode:oficinas_segip2014_ac0f8983 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_segip2014_ac0f8983/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de las oficinas del Servicio General de Identificación Personal (SEGIP)"
    alt_label:
      - "geonode:oficinas_segip2014_ac0f8983"
      - "geodatosbolivia_planificacion_geobolivia_geonode_oficinas_segip2014_ac0f8983"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oficinas_segip2014_ac0f8983/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8127
      sha256: "6536b30915154a920c9171eed6b050c866d3bff2765527bb75ed68cbe4683356"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oficinas_segip2014_ac0f8983/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19694
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oficinas_segip2014_ac0f8983/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21633
      sha256: "82767eb8a44ca7a695f6e5e5d0d333f6ad080f621570bdd8c0ff6fc618b7b664"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_segip2014_ac0f8983/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_segip2014_ac0f8983/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_segip2014_ac0f8983/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.769609, -22.732827, -57.795961, -10.815181]
---

# Localización de las oficinas del Servicio General de Identificación Personal (SEGIP)

Información geoespacial de la distribución y localización de las oficinas del Servicio General de Identificación Personal (SEGIP), institución facultada por Ley para emitir Cédula de Identidad y licencias para conducir del Servicio General de Licencias para Conducir (SEGELIC) en todo lo largo y ancho del Estado Plurinacional de Bolivia. Elaborado por GeoBolivia en el año 2014.

## Ficha técnica

- **Capa original:** `geonode:oficinas_segip2014_ac0f8983`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_oficinas_segip2014_ac0f8983`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oficinas_segip2014_ac0f8983)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 51
- **Extensión WGS84:** `[-68.769609, -22.732827, -57.795961, -10.815181]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_segip2014_ac0f8983/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_oficinas_segip2014_ac0f8983) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oficinas_segip2014_ac0f8983`).
[^metadata]: Metadatos de geonode:oficinas_segip2014_ac0f8983 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_segip2014_ac0f8983/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_segip2014_ac0f8983/datapackage.json`).
