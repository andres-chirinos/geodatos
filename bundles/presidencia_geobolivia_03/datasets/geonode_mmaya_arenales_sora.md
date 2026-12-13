---
type: "Dataset"
title: "Área Protegida \"Arenales Sora\" D-4 - GAM Oruro"
description: "Información Geográfica del Área Protegida \"Arenales Sora\" D-4 creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013. Con el fin de garantizar su conservación, como área protegida del municipio de Oruro, zonas geográficas que, por sus características, sus particularidades y r…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenales_sora"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenales_sora)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arenales_sora/metadata.json"
    title: "Metadatos de geonode:mmaya_arenales_sora en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arenales_sora/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida \"Arenales Sora\" D-4 - GAM Oruro"
    alt_label:
      - "geonode:mmaya_arenales_sora"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenales_sora"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenales_sora/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3160
      sha256: "408d1701523ee00031b4619ff803666bd75c698efb0d1e5fe153cc66c9b81ac2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenales_sora/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1004
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenales_sora/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17302
      sha256: "525f01e490b2b3bf2b0858553e0e9e878d4c62097dd3f5d6cf4fb7c2f1ede06a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arenales_sora/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arenales_sora/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arenales_sora/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.08587, -18.037689, -67.072747, -17.998799]
---

# Área Protegida "Arenales Sora" D-4 - GAM Oruro

Información Geográfica del Área Protegida "Arenales Sora" D-4 creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013. Con el fin de garantizar su conservación, como área protegida del municipio de Oruro, zonas geográficas que, por sus características, sus particularidades y riquezas medioambientales y culturales, son consideradas como patrimonios de las orureñas y orureños, siendo su denominación y ubicación georreferencial bajo el Sistema WGS-84.

## Ficha técnica

- **Capa original:** `geonode:mmaya_arenales_sora`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenales_sora`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenales_sora)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.08587, -18.037689, -67.072747, -17.998799]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arenales_sora/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenales_sora) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenales_sora`).
[^metadata]: Metadatos de geonode:mmaya_arenales_sora en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arenales_sora/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arenales_sora/datapackage.json`).
