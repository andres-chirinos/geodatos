---
type: "Dataset"
title: "Papa Comunidad de Bolivia"
description: "Información geográfica de las comunidades que cultivan papa en el territorio nacional. Dato obtenido del geoportal del Observatorio Agroambiental Productivo en noviembre del 2022."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_papa_comunidad_fb41e614be8c08291450e39_df9e636923aa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_papa_comunidad_fb41e614be8c08291450e39_df9e636923aa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papa_comunidad_fb41e614be8c08291450e393f8dbf5e8_74c3664a/metadata.json"
    title: "Metadatos de geonode:papa_comunidad_fb41e614be8c08291450e393f8dbf5e8_74c3664a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papa_comunidad_fb41e614be8c08291450e393f8dbf5e8_74c3664a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Papa Comunidad de Bolivia"
    alt_label:
      - "geonode:papa_comunidad_fb41e614be8c08291450e393f8dbf5e8_74c3664a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_papa_comunidad_fb41e614be8c08291450e39_df9e636923aa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_papa_comunidad_fb41e614be8c08291450e39_df9e636923aa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1040001
      sha256: "00774e1f2e49ed76b39665e047ef668c047fbe121943e6aecc93d5faf31301ab"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_papa_comunidad_fb41e614be8c08291450e39_df9e636923aa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6864528
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_papa_comunidad_fb41e614be8c08291450e39_df9e636923aa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 732556
      sha256: "f8d7c5e1a366f6762908f93afe368a0a91743fe4acb34dcf1a884d25e5175c54"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papa_comunidad_fb41e614be8c08291450e393f8dbf5e8_74c3664a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papa_comunidad_fb41e614be8c08291450e393f8dbf5e8_74c3664a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papa_comunidad_fb41e614be8c08291450e393f8dbf5e8_74c3664a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.3903, -22.851619, -57.843124, -11.952297]
---

# Papa Comunidad de Bolivia

Información geográfica de las comunidades que cultivan papa en el territorio nacional. Dato obtenido del geoportal del Observatorio Agroambiental Productivo en noviembre del 2022.

## Ficha técnica

- **Capa original:** `geonode:papa_comunidad_fb41e614be8c08291450e393f8dbf5e8_74c3664a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_papa_comunidad_fb41e614be8c08291450e39_df9e636923aa`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_papa_comunidad_fb41e614be8c08291450e39_df9e636923aa)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12183
- **Extensión WGS84:** `[-69.3903, -22.851619, -57.843124, -11.952297]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papa_comunidad_fb41e614be8c08291450e393f8dbf5e8_74c3664a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_papa_comunidad_fb41e614be8c08291450e39_df9e636923aa) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_papa_comunidad_fb41e614be8c08291450e39_df9e636923aa`).
[^metadata]: Metadatos de geonode:papa_comunidad_fb41e614be8c08291450e393f8dbf5e8_74c3664a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papa_comunidad_fb41e614be8c08291450e393f8dbf5e8_74c3664a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papa_comunidad_fb41e614be8c08291450e393f8dbf5e8_74c3664a/datapackage.json`).
