---
type: "Dataset"
title: "Mapa de localización de entidades del Estado Plurinacional de Bolivia, 2014"
description: "El mapa presenta los datos de localización de instituciones (Ministerios, Viceministerios, Entidades Descentralizadas, FFAA, Gobiernos Departamentales y Municipales) del Estado Plurinacional de Bolivia, a través de la cuál se podrá conocer la ubicación, dirección y pagina web de cualquier instituci…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_entidades_estado2014"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_entidades_estado2014)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_entidades_estado2014/metadata.json"
    title: "Metadatos de geonode:entidades_estado2014 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_entidades_estado2014/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de localización de entidades del Estado Plurinacional de Bolivia, 2014"
    alt_label:
      - "geonode:entidades_estado2014"
      - "geodatosbolivia_presidencia_geobolivia_geonode_entidades_estado2014"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_entidades_estado2014/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22155
      sha256: "fd575c66e2371ee5cc8a77ca29a2d8b5d5fe0e887bbe43ecdb8d47c817b5e05f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_entidades_estado2014/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 86018
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_entidades_estado2014/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20468
      sha256: "56e2b9e4fba5b61dcf78d78b4646369aeb81ca3264553e41ff38f06700ceb7b1"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_entidades_estado2014/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_entidades_estado2014/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_entidades_estado2014/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.754708, -21.533931, -63.157239, -11.017901]
---

# Mapa de localización de entidades del Estado Plurinacional de Bolivia, 2014

El mapa presenta los datos de localización de instituciones (Ministerios, Viceministerios, Entidades Descentralizadas, FFAA, Gobiernos Departamentales y Municipales) del Estado Plurinacional de Bolivia, a través de la cuál se podrá conocer la ubicación, dirección y pagina web de cualquier institución que componga el aparato estatal. Elaborado en base a la consulta de direcciones y páginas web institucionales, por la Vicepresidencia del Estado Plurinacional a través de la Agencia para el Desarrollo de la Sociedad de la Información (ADSIB) y GeoBolivia entre mayo y agosto del año 2014, los datos se encuentran bajo actualización constante.

## Ficha técnica

- **Capa original:** `geonode:entidades_estado2014`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_entidades_estado2014`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_entidades_estado2014)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 179
- **Extensión WGS84:** `[-68.754708, -21.533931, -63.157239, -11.017901]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_entidades_estado2014/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_entidades_estado2014) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_entidades_estado2014`).
[^metadata]: Metadatos de geonode:entidades_estado2014 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_entidades_estado2014/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_entidades_estado2014/datapackage.json`).
