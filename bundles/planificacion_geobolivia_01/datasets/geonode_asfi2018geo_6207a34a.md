---
type: "Dataset"
title: "Localización de Entidades Bancarias en Bolivia (2018)"
description: "Información geográfica de la distribución espacial de: Agencias, Oficinas, Cajeros Automáticos Externo Internos, Cajeros Automáticos para Personas con Discapacidad, Puntos de Atención, Sucursales y Ventanillas, de las entidades financieras conocidas como Bancos, las cuales ofrecen servicios de ahor…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_asfi2018geo_6207a34a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_asfi2018geo_6207a34a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi2018geo_6207a34a/metadata.json"
    title: "Metadatos de geonode:asfi2018geo_6207a34a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi2018geo_6207a34a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Entidades Bancarias en Bolivia (2018)"
    alt_label:
      - "geonode:asfi2018geo_6207a34a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_asfi2018geo_6207a34a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_asfi2018geo_6207a34a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 855867
      sha256: "b22e6f0e7a5c2b8317b7dba468f2111047c3cad14da461ac97b0dbd3802f2a1b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_asfi2018geo_6207a34a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6020330
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_asfi2018geo_6207a34a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 161345
      sha256: "83ab07783a4fd2ec2c9d0da49a077e2466e76074d944dadbb3dc3e0b56421d39"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi2018geo_6207a34a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi2018geo_6207a34a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi2018geo_6207a34a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.448425, -22.740447, -57.708011, -10.607155]
---

# Localización de Entidades Bancarias en Bolivia (2018)

Información geográfica de la distribución espacial de: Agencias, Oficinas, Cajeros Automáticos Externo Internos, Cajeros Automáticos para Personas con Discapacidad, Puntos de Atención, Sucursales y Ventanillas, de las entidades financieras conocidas como Bancos, las cuales ofrecen servicios de ahorro créditos en Bolivia. Elaborado por la Autoridad de Supervisión del Sistema Financiero (ASFI) con datos actualizados a mayo 2018.

## Ficha técnica

- **Capa original:** `geonode:asfi2018geo_6207a34a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_asfi2018geo_6207a34a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_asfi2018geo_6207a34a)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11694
- **Extensión WGS84:** `[-69.448425, -22.740447, -57.708011, -10.607155]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi2018geo_6207a34a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_asfi2018geo_6207a34a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_asfi2018geo_6207a34a`).
[^metadata]: Metadatos de geonode:asfi2018geo_6207a34a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi2018geo_6207a34a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi2018geo_6207a34a/datapackage.json`).
