---
type: "Dataset"
title: "LINEAS_MT"
description: "Las líneas de media tensión en Bolivia que son parte del sistema Interconectado Nacional (SIN) y los Sistemas Aislados, que operan principalmente a un nivel de voltaje de 24.9 kV / 14.4 kV (trifásico en estrella de 4 hilos), aunque también existen tramos o redes tradicionales que emplean otros nive…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "aetn_mapas"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_aetn_mapas_henrry_linea_de_media_tensi_n"
    title: "Ítem archivado en Archive.org (geodatosbolivia_aetn_mapas_henrry_linea_de_media_tensi_n)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_linea_de_media_tensi_n/metadata.json"
    title: "Metadatos de HENRRY:Linea De Media Tensión en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_linea_de_media_tensi_n/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-16T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "LINEAS_MT"
    alt_label:
      - "HENRRY:Linea De Media Tensión"
      - "geodatosbolivia_aetn_mapas_henrry_linea_de_media_tensi_n"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_aetn_mapas_henrry_linea_de_media_tensi_n/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14788544
      sha256: "e1149ed173caf1938ca2edb05f090b57ba4e035824e8fd02d54ba1525de3ab27"
    - ref: "https://archive.org/download/geodatosbolivia_aetn_mapas_henrry_linea_de_media_tensi_n/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 376442196
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/aetn_mapas.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_linea_de_media_tensi_n/collection.json"
      format: "application/json"
      publisher:
        name: "Mapas de la Autoridad de Fiscalización de Electricidad y Energía Nuclear"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_linea_de_media_tensi_n/datapackage.json"
      format: "application/json"
      publisher:
        name: "Mapas de la Autoridad de Fiscalización de Electricidad y Energía Nuclear"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_linea_de_media_tensi_n/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.6062, -22.8651, -57.7005, -10.5222]
---

# LINEAS_MT

Las líneas de media tensión en Bolivia que son parte del sistema Interconectado Nacional (SIN) y los Sistemas Aislados, que operan principalmente a un nivel de voltaje de 24.9 kV / 14.4 kV (trifásico en estrella de 4 hilos), aunque también existen tramos o redes tradicionales que emplean otros niveles como 10 kV o 24.9 kV según la región y la distribuidora, los mismos forman parte de la red de distribución primaria, transportando energía desde las subestaciones de transformación hasta los centros de transformación que alimentan las redes de baja tensión.

## Ficha técnica

- **Capa original:** `HENRRY:Linea De Media Tensión`[^metadata]
- **Fuente:** [Mapas de la Autoridad de Fiscalización de Electricidad y Energía Nuclear](../services/aetn_mapas.md)
- **Ítem Archive.org:** [`geodatosbolivia_aetn_mapas_henrry_linea_de_media_tensi_n`](https://archive.org/details/geodatosbolivia_aetn_mapas_henrry_linea_de_media_tensi_n)[^archive]
- **Fecha de archivado:** `2026-11-16`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 730342
- **Extensión WGS84:** `[-69.6062, -22.8651, -57.7005, -10.5222]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_linea_de_media_tensi_n/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_aetn_mapas_henrry_linea_de_media_tensi_n) (`https://archive.org/details/geodatosbolivia_aetn_mapas_henrry_linea_de_media_tensi_n`).
[^metadata]: Metadatos de HENRRY:Linea De Media Tensión en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_linea_de_media_tensi_n/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_linea_de_media_tensi_n/datapackage.json`).
