---
type: "Dataset"
title: "Sub Cuencas Direccion Nacional de Cuencas Hidrograficas - Plan Nacional de Manejo de Cuencas Hidrograficas en Bolivia (PLAMACH-BOL)"
description: "Las sub-cuencas o afluentes. Son los ríos secundarios que desaguan en el río principal. Cada afluente tiene su respectiva cuenca, denominada sub-cuenca."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_subcuencas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_subcuencas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subcuencas/metadata.json"
    title: "Metadatos de geonode:subcuencas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subcuencas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sub Cuencas Direccion Nacional de Cuencas Hidrograficas - Plan Nacional de Manejo de Cuencas Hidrograficas en Bolivia (PLAMACH-BOL)"
    alt_label:
      - "geonode:subcuencas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_subcuencas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_subcuencas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 866439
      sha256: "5a2a16368b7d8dc090cb468e61034c165993a92b23e80249e23f93b0cc0fc705"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_subcuencas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2376937
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_subcuencas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 213704
      sha256: "410dd602e9c947c1d23124c5359019076deacc4fe4f2b13982da3c829bbc6fa8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subcuencas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subcuencas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subcuencas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640125, -22.902296, -57.465709, -9.656503]
---

# Sub Cuencas Direccion Nacional de Cuencas Hidrograficas - Plan Nacional de Manejo de Cuencas Hidrograficas en Bolivia (PLAMACH-BOL)

Las sub-cuencas o afluentes. Son los ríos secundarios que desaguan en el río principal. Cada afluente tiene su respectiva cuenca, denominada sub-cuenca.

## Ficha técnica

- **Capa original:** `geonode:subcuencas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_subcuencas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_subcuencas)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 81
- **Extensión WGS84:** `[-69.640125, -22.902296, -57.465709, -9.656503]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subcuencas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_subcuencas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_subcuencas`).
[^metadata]: Metadatos de geonode:subcuencas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subcuencas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subcuencas/datapackage.json`).
