---
type: "Dataset"
title: "Localización de entidades del Estado Plurinacional de Bolivia (2014)"
description: "Información geoespacial de localización de instituciones (Ministerios, Viceministerios, Entidades Descentralizadas, FFAA, Gobiernos Departamentales y Municipales) del Estado Plurinacional de Bolivia, a través de la cuál se podrá conocer la ubicación, dirección y pagina web de cualquier institución…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_entidades_estado2014_bccf324e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_entidades_estado2014_bccf324e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_entidades_estado2014_bccf324e/metadata.json"
    title: "Metadatos de geonode:entidades_estado2014_bccf324e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_entidades_estado2014_bccf324e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de entidades del Estado Plurinacional de Bolivia (2014)"
    alt_label:
      - "geonode:entidades_estado2014_bccf324e"
      - "geodatosbolivia_planificacion_geobolivia_geonode_entidades_estado2014_bccf324e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_entidades_estado2014_bccf324e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20101
      sha256: "bcf1fda43c6e0b4b02fb20486085716d50a3686539a80499bf8e10695344798b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_entidades_estado2014_bccf324e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 88237
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_entidades_estado2014_bccf324e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20470
      sha256: "fa40fc377c5659dbad031c0f5992af38558145dfa7abd0ad4067f3aed2ae7450"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_entidades_estado2014_bccf324e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_entidades_estado2014_bccf324e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_entidades_estado2014_bccf324e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.754708, -21.533931, -63.157239, -11.017901]
---

# Localización de entidades del Estado Plurinacional de Bolivia (2014)

Información geoespacial de localización de instituciones (Ministerios, Viceministerios, Entidades Descentralizadas, FFAA, Gobiernos Departamentales y Municipales) del Estado Plurinacional de Bolivia, a través de la cuál se podrá conocer la ubicación, dirección y pagina web de cualquier institución que componga el aparato estatal. Elaborado en base a la consulta de direcciones y páginas web institucionales, por la Vicepresidencia del Estado Plurinacional a través de la Agencia para el Desarrollo de la Sociedad de la Información (ADSIB) y GeoBolivia entre mayo y agosto del año 2014, los datos se encuentran bajo actualización constante.

## Ficha técnica

- **Capa original:** `geonode:entidades_estado2014_bccf324e`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_entidades_estado2014_bccf324e`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_entidades_estado2014_bccf324e)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 179
- **Extensión WGS84:** `[-68.754708, -21.533931, -63.157239, -11.017901]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_entidades_estado2014_bccf324e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_entidades_estado2014_bccf324e) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_entidades_estado2014_bccf324e`).
[^metadata]: Metadatos de geonode:entidades_estado2014_bccf324e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_entidades_estado2014_bccf324e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_entidades_estado2014_bccf324e/datapackage.json`).
