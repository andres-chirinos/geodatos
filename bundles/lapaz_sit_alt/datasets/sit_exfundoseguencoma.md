---
type: "Dataset"
title: "Ex Fundo Seguencoma"
description: "Póligono del ex fundo Següencoma,"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_exfundoseguencoma"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_exfundoseguencoma)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_exfundoseguencoma/metadata.json"
    title: "Metadatos de sit:exfundoseguencoma en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_exfundoseguencoma/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ex Fundo Seguencoma"
    alt_label:
      - "sit:exfundoseguencoma"
      - "geodatosbolivia_lapaz_sit_alt_sit_exfundoseguencoma"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_exfundoseguencoma/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18619
      sha256: "b258c8dd7b858e3277284a5167992feb6ecab04ff45cb5b933c441c86c9696f7"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_exfundoseguencoma/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 57874
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_exfundoseguencoma/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20190
      sha256: "23024b101f1d131ab2a7a908f5630b1aad86bc165e972df5e2ee93589418b931"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_exfundoseguencoma/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_exfundoseguencoma/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_exfundoseguencoma/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.126302, -16.559402, -68.093411, -16.52984]
---

# Ex Fundo Seguencoma

Póligono del ex fundo Següencoma,

## Ficha técnica

- **Capa original:** `sit:exfundoseguencoma`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_exfundoseguencoma`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_exfundoseguencoma)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.126302, -16.559402, -68.093411, -16.52984]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_exfundoseguencoma/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_exfundoseguencoma) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_exfundoseguencoma`).
[^metadata]: Metadatos de sit:exfundoseguencoma en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_exfundoseguencoma/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_exfundoseguencoma/datapackage.json`).
