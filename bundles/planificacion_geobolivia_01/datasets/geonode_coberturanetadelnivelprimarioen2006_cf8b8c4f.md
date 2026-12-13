---
type: "Dataset"
title: "Cobertura neta del nivel primario (en %) Bolivia (2006)"
description: "Información geoespacial que representa en porcentaje la tasa de cobertura y culminación de educación del nivel primario, definida en base a la cobertura neta de población entre 6 y 13 años matriculada en el nivel primario. Elaborado por la Unidad de Análisis de Políticas Sociales y Económicas en 20…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_coberturanetadelnivelprimarioen2006_cf8b8c4f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_coberturanetadelnivelprimarioen2006_cf8b8c4f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coberturanetadelnivelprimarioen2006_cf8b8c4f/metadata.json"
    title: "Metadatos de geonode:coberturanetadelnivelprimarioen2006_cf8b8c4f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coberturanetadelnivelprimarioen2006_cf8b8c4f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura neta del nivel primario (en %) Bolivia (2006)"
    alt_label:
      - "geonode:coberturanetadelnivelprimarioen2006_cf8b8c4f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_coberturanetadelnivelprimarioen2006_cf8b8c4f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_coberturanetadelnivelprimarioen2006_cf8b8c4f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7586773
      sha256: "e0472b13cb708c5375b08fe4e00f61d2b8e1a5c7a0b38bb22bd7842fd356edd9"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_coberturanetadelnivelprimarioen2006_cf8b8c4f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24560293
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_coberturanetadelnivelprimarioen2006_cf8b8c4f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2013814
      sha256: "202cb4ac8cf243c4cb54d012ca16651efb71f4b658cbdb97f179ca59597164d5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coberturanetadelnivelprimarioen2006_cf8b8c4f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coberturanetadelnivelprimarioen2006_cf8b8c4f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coberturanetadelnivelprimarioen2006_cf8b8c4f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644955, -22.907245, -57.454433, -9.670213]
---

# Cobertura neta del nivel primario (en %) Bolivia (2006)

Información geoespacial que representa en porcentaje la tasa de cobertura y culminación de educación del nivel primario, definida en base a la cobertura neta de población entre 6 y 13 años matriculada en el nivel primario. Elaborado por la Unidad de Análisis de Políticas Sociales y Económicas en 2006, tomando como referencia datos del Sistema de Información Educativa (Ministerio de Educación y Culturas) y proyecciones (Instituto Nacional de Estadística).

## Ficha técnica

- **Capa original:** `geonode:coberturanetadelnivelprimarioen2006_cf8b8c4f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_coberturanetadelnivelprimarioen2006_cf8b8c4f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_coberturanetadelnivelprimarioen2006_cf8b8c4f)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 334
- **Extensión WGS84:** `[-69.644955, -22.907245, -57.454433, -9.670213]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coberturanetadelnivelprimarioen2006_cf8b8c4f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_coberturanetadelnivelprimarioen2006_cf8b8c4f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_coberturanetadelnivelprimarioen2006_cf8b8c4f`).
[^metadata]: Metadatos de geonode:coberturanetadelnivelprimarioen2006_cf8b8c4f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coberturanetadelnivelprimarioen2006_cf8b8c4f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coberturanetadelnivelprimarioen2006_cf8b8c4f/datapackage.json`).
