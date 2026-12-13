---
type: "Dataset"
title: "LINEA_AT"
description: "El Sistema Interconectado Nacional (SIN) cuenta con líneas de transmisión con una tensión de 69 kV, 115 kV, 230 kV y 500 kV las cuales interconectan los departamentos de Cochabamba, Santa Cruz, Oruro, La Paz, Beni, Potosí, Chuquisaca y Tarija. El SIN está compuesto por ocho áreas definidas: Norte (…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "aetn_mapas"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_aetn_mapas_henrry_lineas_de_alta_tensi_n"
    title: "Ítem archivado en Archive.org (geodatosbolivia_aetn_mapas_henrry_lineas_de_alta_tensi_n)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_lineas_de_alta_tensi_n/metadata.json"
    title: "Metadatos de HENRRY:Lineas De Alta Tensión en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_lineas_de_alta_tensi_n/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-16T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "LINEA_AT"
    alt_label:
      - "HENRRY:Lineas De Alta Tensión"
      - "geodatosbolivia_aetn_mapas_henrry_lineas_de_alta_tensi_n"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_aetn_mapas_henrry_lineas_de_alta_tensi_n/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 186537
      sha256: "8587e708636609123b8f1eabb5e2eb778afe1af3858fc640032e40059bec32c7"
    - ref: "https://archive.org/download/geodatosbolivia_aetn_mapas_henrry_lineas_de_alta_tensi_n/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 695155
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_lineas_de_alta_tensi_n/collection.json"
      format: "application/json"
      publisher:
        name: "Mapas de la Autoridad de Fiscalización de Electricidad y Energía Nuclear"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_lineas_de_alta_tensi_n/datapackage.json"
      format: "application/json"
      publisher:
        name: "Mapas de la Autoridad de Fiscalización de Electricidad y Energía Nuclear"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_lineas_de_alta_tensi_n/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.0416, -22.7151, -57.8537, -10.744]
---

# LINEA_AT

El Sistema Interconectado Nacional (SIN) cuenta con líneas de transmisión con una tensión de 69 kV, 115 kV, 230 kV y 500 kV las cuales interconectan los departamentos de Cochabamba, Santa Cruz, Oruro, La Paz, Beni, Potosí, Chuquisaca y Tarija. El SIN está compuesto por ocho áreas definidas: Norte (La Paz), Trinidad (Beni), Oriental (Santa Cruz), Central (Cochabamba), Oruro (Oruro), Sur (Potosí), Sur (Chuquisaca) y Tarija (Tarija). El Sistema Troncal de Interconexión (STI) que forma parte del SIN, comprende todas las líneas de Alta Tensión, incluidas las subestaciones, en las cuales el flujo de electricidad es bidireccional, mismo que está en funcionamiento en toda Bolivia, excepto el Departamento de Pando.

## Ficha técnica

- **Capa original:** `HENRRY:Lineas De Alta Tensión`[^metadata]
- **Fuente:** [Mapas de la Autoridad de Fiscalización de Electricidad y Energía Nuclear](../services/aetn_mapas.md)
- **Ítem Archive.org:** [`geodatosbolivia_aetn_mapas_henrry_lineas_de_alta_tensi_n`](https://archive.org/details/geodatosbolivia_aetn_mapas_henrry_lineas_de_alta_tensi_n)[^archive]
- **Fecha de archivado:** `2026-11-16`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 337
- **Extensión WGS84:** `[-69.0416, -22.7151, -57.8537, -10.744]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_lineas_de_alta_tensi_n/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_aetn_mapas_henrry_lineas_de_alta_tensi_n) (`https://archive.org/details/geodatosbolivia_aetn_mapas_henrry_lineas_de_alta_tensi_n`).
[^metadata]: Metadatos de HENRRY:Lineas De Alta Tensión en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_lineas_de_alta_tensi_n/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_lineas_de_alta_tensi_n/datapackage.json`).
