---
type: "Dataset"
title: "Zonas afectadas por inundaciones en la cuenca del río mamoré y sus afluentes (2007)"
description: "Información geoespacial de las zonas afectadas por inundaciones en la cuenca del río Mamoré y sus afluentes, especialmente causados por efectos del Fenómeno del niño, como las inundaciones, desborde de ríos, deslizamientos por lluvias, etc. Elaborado por el Instituto Nacional de Reforma Agraria en…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_inundacion2007_5739f7fa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_inundacion2007_5739f7fa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_inundacion2007_5739f7fa/metadata.json"
    title: "Metadatos de geonode:inundacion2007_5739f7fa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_inundacion2007_5739f7fa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonas afectadas por inundaciones en la cuenca del río mamoré y sus afluentes (2007)"
    alt_label:
      - "geonode:inundacion2007_5739f7fa"
      - "geodatosbolivia_planificacion_geobolivia_geonode_inundacion2007_5739f7fa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_inundacion2007_5739f7fa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 454888
      sha256: "ad675c03bf80ef83c036302b73c04f8cc8380eb4deb101ed1d23fe0a6de1a931"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_inundacion2007_5739f7fa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1272325
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_inundacion2007_5739f7fa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 114085
      sha256: "75fd26e3c1bdab22258dfe46fc65bf42384e0e3a613e72186794547a00f49ee3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_inundacion2007_5739f7fa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_inundacion2007_5739f7fa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_inundacion2007_5739f7fa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.931156, -18.059975, -62.614086, -11.706137]
---

# Zonas afectadas por inundaciones en la cuenca del río mamoré y sus afluentes (2007)

Información geoespacial de las zonas afectadas por inundaciones en la cuenca del río Mamoré y sus afluentes, especialmente causados por efectos del Fenómeno del niño, como las inundaciones, desborde de ríos, deslizamientos por lluvias, etc. Elaborado por el Instituto Nacional de Reforma Agraria en el año 2007 a escala 1:250000.

## Ficha técnica

- **Capa original:** `geonode:inundacion2007_5739f7fa`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_inundacion2007_5739f7fa`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_inundacion2007_5739f7fa)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.931156, -18.059975, -62.614086, -11.706137]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_inundacion2007_5739f7fa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_inundacion2007_5739f7fa) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_inundacion2007_5739f7fa`).
[^metadata]: Metadatos de geonode:inundacion2007_5739f7fa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_inundacion2007_5739f7fa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_inundacion2007_5739f7fa/datapackage.json`).
