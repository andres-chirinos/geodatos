---
type: "Dataset"
title: "Papa Comunidad de Bolivia"
description: "Información geográfica de las comunidades que cultivan papa en el territorio nacional. Dato obtenido del geoportal del Observatorio Agroambiental Productivo en noviembre del 2022."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_papa_comunidad_fb41e614be8c08291450e393f8dbf5e8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_papa_comunidad_fb41e614be8c08291450e393f8dbf5e8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_papa_comunidad_fb41e614be8c08291450e393f8dbf5e8/metadata.json"
    title: "Metadatos de geonode:papa_comunidad_fb41e614be8c08291450e393f8dbf5e8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_papa_comunidad_fb41e614be8c08291450e393f8dbf5e8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Papa Comunidad de Bolivia"
    alt_label:
      - "geonode:papa_comunidad_fb41e614be8c08291450e393f8dbf5e8"
      - "geodatosbolivia_presidencia_geobolivia_geonode_papa_comunidad_fb41e614be8c08291450e393f8dbf5e8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_papa_comunidad_fb41e614be8c08291450e393f8dbf5e8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1173620
      sha256: "675da1d57f91419ebaa7f16484d96ff94de12d7534d68307335acb64c034821a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_papa_comunidad_fb41e614be8c08291450e393f8dbf5e8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6668467
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_papa_comunidad_fb41e614be8c08291450e393f8dbf5e8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 733350
      sha256: "d9a03901ca4fe46a4b47421c58107b33292dd3aee7377de0799d0baf6f337928"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_papa_comunidad_fb41e614be8c08291450e393f8dbf5e8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_papa_comunidad_fb41e614be8c08291450e393f8dbf5e8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_papa_comunidad_fb41e614be8c08291450e393f8dbf5e8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.3903, -22.851619, -57.843124, -11.952297]
---

# Papa Comunidad de Bolivia

Información geográfica de las comunidades que cultivan papa en el territorio nacional. Dato obtenido del geoportal del Observatorio Agroambiental Productivo en noviembre del 2022.

## Ficha técnica

- **Capa original:** `geonode:papa_comunidad_fb41e614be8c08291450e393f8dbf5e8`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_papa_comunidad_fb41e614be8c08291450e393f8dbf5e8`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_papa_comunidad_fb41e614be8c08291450e393f8dbf5e8)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12183
- **Extensión WGS84:** `[-69.3903, -22.851619, -57.843124, -11.952297]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_papa_comunidad_fb41e614be8c08291450e393f8dbf5e8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_papa_comunidad_fb41e614be8c08291450e393f8dbf5e8) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_papa_comunidad_fb41e614be8c08291450e393f8dbf5e8`).
[^metadata]: Metadatos de geonode:papa_comunidad_fb41e614be8c08291450e393f8dbf5e8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_papa_comunidad_fb41e614be8c08291450e393f8dbf5e8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_papa_comunidad_fb41e614be8c08291450e393f8dbf5e8/datapackage.json`).
