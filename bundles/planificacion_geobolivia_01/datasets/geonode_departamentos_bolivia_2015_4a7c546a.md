---
type: "Dataset"
title: "Límite de Departamentos del Estado Plurinacional de Bolivia (2015)"
description: "Información geoespacial de la división política-administrativa de los 9 departamentos de Bolivia, entidades subnacionales mayores en las que se subdivide el territorio del Estado Plurinacional, que de acuerdo a la Constitución Política del Estado poseen ineludiblemente, continuidad territorial y de…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_departamentos_bolivia_2015_4a7c546a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_departamentos_bolivia_2015_4a7c546a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_bolivia_2015_4a7c546a/metadata.json"
    title: "Metadatos de geonode:departamentos_bolivia_2015_4a7c546a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_bolivia_2015_4a7c546a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Límite de Departamentos del Estado Plurinacional de Bolivia (2015)"
    alt_label:
      - "geonode:departamentos_bolivia_2015_4a7c546a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_departamentos_bolivia_2015_4a7c546a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_departamentos_bolivia_2015_4a7c546a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2250189
      sha256: "cecc3ac937dd85f0322e1692fff0f20144ac1bda0bd542ee4c5296ffb9318ea2"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_departamentos_bolivia_2015_4a7c546a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7133978
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_departamentos_bolivia_2015_4a7c546a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 369536
      sha256: "83ae6ed699fc5a4420a200d425fc9a00e3cdf25c905641dae8deb7777b3f0d77"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_bolivia_2015_4a7c546a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_bolivia_2015_4a7c546a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_bolivia_2015_4a7c546a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Límite de Departamentos del Estado Plurinacional de Bolivia (2015)

Información geoespacial de la división política-administrativa de los 9 departamentos de Bolivia, entidades subnacionales mayores en las que se subdivide el territorio del Estado Plurinacional, que de acuerdo a la Constitución Política del Estado poseen ineludiblemente, continuidad territorial y desde el 4 de abril de 2010, cuentan con autonomía reconocida a nivel ejecutivo y legislativo pero no judicial. Dato del ex Ministerio de las Autonomías hoy Viceministerio de Autonomías, que proviene de la información de los 339 municipios del año 2015, esta información es solo de carácter referencial, puesta a disposición por GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:departamentos_bolivia_2015_4a7c546a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_departamentos_bolivia_2015_4a7c546a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_departamentos_bolivia_2015_4a7c546a)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_bolivia_2015_4a7c546a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_departamentos_bolivia_2015_4a7c546a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_departamentos_bolivia_2015_4a7c546a`).
[^metadata]: Metadatos de geonode:departamentos_bolivia_2015_4a7c546a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_bolivia_2015_4a7c546a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_bolivia_2015_4a7c546a/datapackage.json`).
