---
type: "Dataset"
title: "Producción de Avena en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican en las zonas de los Yungas Chapare, Valles Cerrados, Altiplano Norte y Altiplano Central. El área con mayor producción se ubica en el Altiplano Norte, municipios circundantes al lago Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_avena_eaea3030"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_avena_eaea3030)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_avena_eaea3030/metadata.json"
    title: "Metadatos de geonode:avena_eaea3030 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_avena_eaea3030/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Avena en el Departamento de La Paz"
    alt_label:
      - "geonode:avena_eaea3030"
      - "geodatosbolivia_planificacion_geobolivia_geonode_avena_eaea3030"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_avena_eaea3030/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 977141
      sha256: "af8c8836f01fa7645070f10ea5e470a6cc3d3ce5d91d2c78ada270bc69357ec4"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_avena_eaea3030/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2441531
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_avena_eaea3030/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 201591
      sha256: "0a6c76a26a86d70d8c674b1f61dd4bd8eddbdc53ff2210be1eeab760cd50ecd5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_avena_eaea3030/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_avena_eaea3030/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_avena_eaea3030/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468839, -18.046856, -66.732113, -14.497991]
---

# Producción de Avena en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican en las zonas de los Yungas Chapare, Valles Cerrados, Altiplano Norte y Altiplano Central. El área con mayor producción se ubica en el Altiplano Norte, municipios circundantes al lago Titicaca.

## Ficha técnica

- **Capa original:** `geonode:avena_eaea3030`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_avena_eaea3030`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_avena_eaea3030)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 66
- **Extensión WGS84:** `[-69.468839, -18.046856, -66.732113, -14.497991]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_avena_eaea3030/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_avena_eaea3030) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_avena_eaea3030`).
[^metadata]: Metadatos de geonode:avena_eaea3030 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_avena_eaea3030/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_avena_eaea3030/datapackage.json`).
