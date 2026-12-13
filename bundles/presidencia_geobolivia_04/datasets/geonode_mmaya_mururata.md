---
type: "Dataset"
title: "Serranías del Mururata - GAM Yanacachi"
description: "Información geográfica de las Serranías de Mururata, creada a través de la Ley Municipal G.A.M.Y. Nº 007/2020 de fecha 12 de diciembre de 2020, en la que se declara como Área Protegida para la Reserva de agua y bosques montañosos \"Serranías del Mururata\", con una superficie de 18.320 ha, ubicada en…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_mururata"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_mururata)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_mururata/metadata.json"
    title: "Metadatos de geonode:mmaya_mururata en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_mururata/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Serranías del Mururata - GAM Yanacachi"
    alt_label:
      - "geonode:mmaya_mururata"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_mururata"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_mururata/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13565
      sha256: "880fc602c6bede2c0d6e38df5d7206030e98d937804bd01ecbae67e9fc63506b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_mururata/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18903
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_mururata/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26899
      sha256: "5b22432ab840c33c09ec051ed09da202ace88f39c5eb8491c01d11b0a003dbd3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_mururata/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_mururata/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_mururata/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.844998, -16.533534, -67.611285, -16.40157]
---

# Serranías del Mururata - GAM Yanacachi

Información geográfica de las Serranías de Mururata, creada a través de la Ley Municipal G.A.M.Y. Nº 007/2020 de fecha 12 de diciembre de 2020, en la que se declara como Área Protegida para la Reserva de agua y bosques montañosos "Serranías del Mururata", con una superficie de 18.320 ha, ubicada en la jurisdicción del municipio de Yanacachi del departamento de La Paz, así como todo su ecosistema, el cual es considerado de vital importancia para asegurar las funciones ambientales, conservación de especies biológicas en peligro de extinción y desarrollo sostenible para bienestar de las comunidades locales y el municipio.

## Ficha técnica

- **Capa original:** `geonode:mmaya_mururata`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_mururata`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_mururata)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.844998, -16.533534, -67.611285, -16.40157]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_mururata/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_mururata) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_mururata`).
[^metadata]: Metadatos de geonode:mmaya_mururata en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_mururata/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_mururata/datapackage.json`).
