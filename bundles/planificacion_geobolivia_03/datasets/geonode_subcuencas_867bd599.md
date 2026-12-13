---
type: "Dataset"
title: "Sub Cuencas Dirección Nacional de Cuencas Hidrográficas - Plan Nacional de Manejo de Cuencas Hidrográficas en Bolivia (PLAMACH-BOL)"
description: "Las sub-cuencas o afluentes. Son los ríos secundarios que desaguan en el río principal. Cada afluente tiene su respectiva cuenca, denominada sub-cuenca."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_subcuencas_867bd599"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_subcuencas_867bd599)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subcuencas_867bd599/metadata.json"
    title: "Metadatos de geonode:subcuencas_867bd599 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subcuencas_867bd599/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sub Cuencas Dirección Nacional de Cuencas Hidrográficas - Plan Nacional de Manejo de Cuencas Hidrográficas en Bolivia (PLAMACH-BOL)"
    alt_label:
      - "geonode:subcuencas_867bd599"
      - "geodatosbolivia_planificacion_geobolivia_geonode_subcuencas_867bd599"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_subcuencas_867bd599/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 772934
      sha256: "ef3aceec06367ed12bb6d72174ab109006b6357982c0d9e79dc94877edbf7d35"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_subcuencas_867bd599/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2377981
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_subcuencas_867bd599/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 213704
      sha256: "410dd602e9c947c1d23124c5359019076deacc4fe4f2b13982da3c829bbc6fa8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subcuencas_867bd599/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subcuencas_867bd599/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subcuencas_867bd599/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640125, -22.902296, -57.465709, -9.656503]
---

# Sub Cuencas Dirección Nacional de Cuencas Hidrográficas - Plan Nacional de Manejo de Cuencas Hidrográficas en Bolivia (PLAMACH-BOL)

Las sub-cuencas o afluentes. Son los ríos secundarios que desaguan en el río principal. Cada afluente tiene su respectiva cuenca, denominada sub-cuenca.

## Ficha técnica

- **Capa original:** `geonode:subcuencas_867bd599`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_subcuencas_867bd599`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_subcuencas_867bd599)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 81
- **Extensión WGS84:** `[-69.640125, -22.902296, -57.465709, -9.656503]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subcuencas_867bd599/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_subcuencas_867bd599) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_subcuencas_867bd599`).
[^metadata]: Metadatos de geonode:subcuencas_867bd599 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subcuencas_867bd599/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subcuencas_867bd599/datapackage.json`).
