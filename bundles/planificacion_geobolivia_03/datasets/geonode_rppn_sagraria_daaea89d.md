---
type: "Dataset"
title: "Reserva privada patrimonio natural - Superintendencia Agraria (2002)"
description: "Información geoespacial de las reservas privadas patrimoniales naturales de Bolivia, en ese contexto, el establecimiento de áreas protegidas en tierras de propiedad privada es una opción muy importante para complementar el sistema de áreas protegidas existentes. Publicado por el Ministerio de Plani…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rppn_sagraria_daaea89d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_rppn_sagraria_daaea89d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rppn_sagraria_daaea89d/metadata.json"
    title: "Metadatos de geonode:rppn_sagraria_daaea89d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rppn_sagraria_daaea89d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Reserva privada patrimonio natural - Superintendencia Agraria (2002)"
    alt_label:
      - "geonode:rppn_sagraria_daaea89d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_rppn_sagraria_daaea89d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rppn_sagraria_daaea89d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 70581
      sha256: "7ae87162e14f6a52ca14517785156509a3c8b1ffbbd770703bf066889385914f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rppn_sagraria_daaea89d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 189680
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rppn_sagraria_daaea89d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40704
      sha256: "edc162e43fe196a44c6b1b0701d15ec1ac3a7688ef53f0da58cb892cae3a47ea"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rppn_sagraria_daaea89d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rppn_sagraria_daaea89d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rppn_sagraria_daaea89d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.545295, -22.241791, -60.315284, -12.519177]
---

# Reserva privada patrimonio natural - Superintendencia Agraria (2002)

Información geoespacial de las reservas privadas patrimoniales naturales de Bolivia, en ese contexto, el establecimiento de áreas protegidas en tierras de propiedad privada es una opción muy importante para complementar el sistema de áreas protegidas existentes. Publicado por el Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:rppn_sagraria_daaea89d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_rppn_sagraria_daaea89d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rppn_sagraria_daaea89d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 75
- **Extensión WGS84:** `[-68.545295, -22.241791, -60.315284, -12.519177]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rppn_sagraria_daaea89d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_rppn_sagraria_daaea89d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rppn_sagraria_daaea89d`).
[^metadata]: Metadatos de geonode:rppn_sagraria_daaea89d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rppn_sagraria_daaea89d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rppn_sagraria_daaea89d/datapackage.json`).
