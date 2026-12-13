---
type: "Dataset"
title: "Localización de Sucursales y Supermercados EMAPA (2017)"
description: "Información geoespacial de las sucursales y supermercados de la Empresa de Apoyo a la Producción de Alimentos (EMAPA), estos espacios son para la comercialización de los productos nacionales y promocionar la industria nacional evitando la especulación de precios. Elaborado por EMAPA y actualizado a…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_sucursales_emapa_90a8da2f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_sucursales_emapa_90a8da2f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sucursales_emapa_90a8da2f/metadata.json"
    title: "Metadatos de geonode:sucursales_emapa_90a8da2f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sucursales_emapa_90a8da2f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Sucursales y Supermercados EMAPA (2017)"
    alt_label:
      - "geonode:sucursales_emapa_90a8da2f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_sucursales_emapa_90a8da2f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_sucursales_emapa_90a8da2f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6600
      sha256: "a3bebe0108bea70e5394094429d8fb0e490fc7afb7a5659b2c56d79356bdd141"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_sucursales_emapa_90a8da2f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13428
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_sucursales_emapa_90a8da2f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19856
      sha256: "1df60b9179dc043d3bba9ae6b786ab11080c97da9acf5c957bb4d44cb8177cba"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sucursales_emapa_90a8da2f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sucursales_emapa_90a8da2f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sucursales_emapa_90a8da2f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.20977, -22.003679, -63.205881, -10.815912]
---

# Localización de Sucursales y Supermercados EMAPA (2017)

Información geoespacial de las sucursales y supermercados de la Empresa de Apoyo a la Producción de Alimentos (EMAPA), estos espacios son para la comercialización de los productos nacionales y promocionar la industria nacional evitando la especulación de precios. Elaborado por EMAPA y actualizado a marzo del 2017.

## Ficha técnica

- **Capa original:** `geonode:sucursales_emapa_90a8da2f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_sucursales_emapa_90a8da2f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_sucursales_emapa_90a8da2f)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 40
- **Extensión WGS84:** `[-68.20977, -22.003679, -63.205881, -10.815912]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sucursales_emapa_90a8da2f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_sucursales_emapa_90a8da2f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_sucursales_emapa_90a8da2f`).
[^metadata]: Metadatos de geonode:sucursales_emapa_90a8da2f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sucursales_emapa_90a8da2f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sucursales_emapa_90a8da2f/datapackage.json`).
