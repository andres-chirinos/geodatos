---
type: "Dataset"
title: "Suelos de la macrorregión del chaco boliviano (2006)"
description: "Información geoespacial de la identificación de 67 unidades de suelo, determinadas en base 1656 descripciones de suelo, obtenidas en trabajo de campo tomando como base la delimitación de unidades homogéneas en cuanto a formas de la tierra, provincia fisiográfica y a nivel de gran paisaje, contrasta…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_gran_chaco_suelos_cd500785"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_gran_chaco_suelos_cd500785)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gran_chaco_suelos_cd500785/metadata.json"
    title: "Metadatos de geonode:gran_chaco_suelos_cd500785 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gran_chaco_suelos_cd500785/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Suelos de la macrorregión del chaco boliviano (2006)"
    alt_label:
      - "geonode:gran_chaco_suelos_cd500785"
      - "geodatosbolivia_planificacion_geobolivia_geonode_gran_chaco_suelos_cd500785"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_gran_chaco_suelos_cd500785/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1121153
      sha256: "a9a27e53a42d80cd52ffa0c0ec6312289f0d7f4e9cdefe06c8c7319fe69f9325"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_gran_chaco_suelos_cd500785/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3816689
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_gran_chaco_suelos_cd500785/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 464427
      sha256: "018544a668ca9aa865c9d5d9cce5550071a697c3b346dac24a47c5bc0bbc7326"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gran_chaco_suelos_cd500785/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gran_chaco_suelos_cd500785/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gran_chaco_suelos_cd500785/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.441418, -22.338207, -58.773683, -18.00804]
---

# Suelos de la macrorregión del chaco boliviano (2006)

Información geoespacial de la identificación de 67 unidades de suelo, determinadas en base 1656 descripciones de suelo, obtenidas en trabajo de campo tomando como base la delimitación de unidades homogéneas en cuanto a formas de la tierra, provincia fisiográfica y a nivel de gran paisaje, contrastando los elementos antes mencionados con análisis químicos de suelos (pH, % aluminio, % fósforo, % potasio, % magnesio, % calcio, % sodio y materia orgánica). Elaborado por el proyecto "Plan de ordenamiento territorial del chaco boliviano" (PLANCHACO) en el año 2006, producto del esfuerzo del Estado Boliviano, a través del Ministerio de Planificación del Desarrollo, mediante el Viceministerio de Planificación Territorial y Medio Ambiente en coordinación con la Mancomunidad de Municipios del Chaco Boliviano (MANCHABOL) con el apoyo financiero del PNUD.

## Ficha técnica

- **Capa original:** `geonode:gran_chaco_suelos_cd500785`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_gran_chaco_suelos_cd500785`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_gran_chaco_suelos_cd500785)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 657
- **Extensión WGS84:** `[-64.441418, -22.338207, -58.773683, -18.00804]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gran_chaco_suelos_cd500785/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_gran_chaco_suelos_cd500785) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_gran_chaco_suelos_cd500785`).
[^metadata]: Metadatos de geonode:gran_chaco_suelos_cd500785 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gran_chaco_suelos_cd500785/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gran_chaco_suelos_cd500785/datapackage.json`).
