---
type: "Dataset"
title: "Área Protegida y Patrimonio Natural las Serranías del Pokotaica - GAM Capinota"
description: "Información geográfica del Área Protegida y Patrimonio Natural las Serranías del Pokotaica, creada mediante la Ordenanza Municipal 016/2012 de fecha 26 de abril de 2012. Ubicado en el municipio de Capinota del departamento de Cochabamba, se encuentra en la zona subandina de elevación considerable y…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serranias_pokotaica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serranias_pokotaica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serranias_pokotaica/metadata.json"
    title: "Metadatos de geonode:mmaya_serranias_pokotaica en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serranias_pokotaica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida y Patrimonio Natural las Serranías del Pokotaica - GAM Capinota"
    alt_label:
      - "geonode:mmaya_serranias_pokotaica"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serranias_pokotaica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serranias_pokotaica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3385
      sha256: "5dce600d82d8c1e6fcda4fb3f28387b2caa1e2183e33b8aa43138606ba3f8d4f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serranias_pokotaica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2542
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serranias_pokotaica/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17780
      sha256: "4f9929f9f3c54c58008ba8a0f94d12e7b5154b44461b4ab9a96d24d29a353ecb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serranias_pokotaica/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serranias_pokotaica/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serranias_pokotaica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.27867, -17.725218, -66.265216, -17.711117]
---

# Área Protegida y Patrimonio Natural las Serranías del Pokotaica - GAM Capinota

Información geográfica del Área Protegida y Patrimonio Natural las Serranías del Pokotaica, creada mediante la Ordenanza Municipal 016/2012 de fecha 26 de abril de 2012. Ubicado en el municipio de Capinota del departamento de Cochabamba, se encuentra en la zona subandina de elevación considerable y con una variedad local, como también de fauna silvestre, estas serranías se las consideró como área protegida y patrimonio natural para conservar las especies nativas como también ser un sector turístico de gran afluencia de visitantes.

## Ficha técnica

- **Capa original:** `geonode:mmaya_serranias_pokotaica`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serranias_pokotaica`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serranias_pokotaica)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.27867, -17.725218, -66.265216, -17.711117]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serranias_pokotaica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serranias_pokotaica) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serranias_pokotaica`).
[^metadata]: Metadatos de geonode:mmaya_serranias_pokotaica en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serranias_pokotaica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serranias_pokotaica/datapackage.json`).
