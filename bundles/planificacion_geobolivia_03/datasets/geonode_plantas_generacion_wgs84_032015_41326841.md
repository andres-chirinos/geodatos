---
type: "Dataset"
title: "Generación eléctrica en Bolivia (2015)"
description: "Distribución y localización espacial de la generación de energía eléctrica en Bolivia mostrando centrales hidroeléctricas que aprovechan la fuerza del agua de los ríos para producir electricidad y termoeléctricas que producen electricidad utilizando energía del petroleo. Elaborado por la Autoridad…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_plantas_generacion_wgs84_032015_41326841"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_plantas_generacion_wgs84_032015_41326841)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plantas_generacion_wgs84_032015_41326841/metadata.json"
    title: "Metadatos de geonode:plantas_generacion_wgs84_032015_41326841 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plantas_generacion_wgs84_032015_41326841/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Generación eléctrica en Bolivia (2015)"
    alt_label:
      - "geonode:plantas_generacion_wgs84_032015_41326841"
      - "geodatosbolivia_planificacion_geobolivia_geonode_plantas_generacion_wgs84_032015_41326841"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_plantas_generacion_wgs84_032015_41326841/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11834
      sha256: "cdbdcb636ade0380dd3616df978abffeea99424f65ed515cd61d34f0558ae922"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_plantas_generacion_wgs84_032015_41326841/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 41164
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_plantas_generacion_wgs84_032015_41326841/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25280
      sha256: "b25d1cb817777cd3074907ff507908705ad668618031fa88309322ac379f3c4a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plantas_generacion_wgs84_032015_41326841/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plantas_generacion_wgs84_032015_41326841/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plantas_generacion_wgs84_032015_41326841/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.762551, -22.726243, -58.043194, -10.536779]
---

# Generación eléctrica en Bolivia (2015)

Distribución y localización espacial de la generación de energía eléctrica en Bolivia mostrando centrales hidroeléctricas que aprovechan la fuerza del agua de los ríos para producir electricidad y termoeléctricas que producen electricidad utilizando energía del petroleo. Elaborado por la Autoridad de fiscalización y control de electricidad (AE) con datos actualizados a marzo de 2015 a escala 1:4500000.

## Ficha técnica

- **Capa original:** `geonode:plantas_generacion_wgs84_032015_41326841`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_plantas_generacion_wgs84_032015_41326841`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_plantas_generacion_wgs84_032015_41326841)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 98
- **Extensión WGS84:** `[-68.762551, -22.726243, -58.043194, -10.536779]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plantas_generacion_wgs84_032015_41326841/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_plantas_generacion_wgs84_032015_41326841) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_plantas_generacion_wgs84_032015_41326841`).
[^metadata]: Metadatos de geonode:plantas_generacion_wgs84_032015_41326841 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plantas_generacion_wgs84_032015_41326841/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plantas_generacion_wgs84_032015_41326841/datapackage.json`).
