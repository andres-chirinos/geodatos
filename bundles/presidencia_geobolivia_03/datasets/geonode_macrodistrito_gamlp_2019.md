---
type: "Dataset"
title: "Mapa Macrodistritos Municipio de La Paz, Bolivia 2020"
description: "El municipio Nuestra Señora de La Paz se halla dividido, para su administración, en 9 macrodistritos, cada uno de ellos bajo la tuición de una subalcaldía y una autoridad denominada subalcalde, a través de estas entidades se descentralizan algunas actividades administrativas e impositivas. Estos ma…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_macrodistrito_gamlp_2019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_macrodistrito_gamlp_2019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_macrodistrito_gamlp_2019/metadata.json"
    title: "Metadatos de geonode:macrodistrito_gamlp_2019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_macrodistrito_gamlp_2019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Macrodistritos Municipio de La Paz, Bolivia 2020"
    alt_label:
      - "geonode:macrodistrito_gamlp_2019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_macrodistrito_gamlp_2019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_macrodistrito_gamlp_2019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 133546
      sha256: "750ed89bbd4f0edb0939357347e376fbd408004f5ebea898a62d08e8b283f853"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_macrodistrito_gamlp_2019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 408924
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_macrodistrito_gamlp_2019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44862
      sha256: "0cfd63927d478fa8c91115de3a69b431c667236bda0834634c95b88ed461f46d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_macrodistrito_gamlp_2019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_macrodistrito_gamlp_2019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_macrodistrito_gamlp_2019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261104, -16.608977, -67.623439, -15.496734]
---

# Mapa Macrodistritos Municipio de La Paz, Bolivia 2020

El municipio Nuestra Señora de La Paz se halla dividido, para su administración, en 9 macrodistritos, cada uno de ellos bajo la tuición de una subalcaldía y una autoridad denominada subalcalde, a través de estas entidades se descentralizan algunas actividades administrativas e impositivas. Estos macrodistritos son: Centro, Cotahuma, Hampaturi, Mallasa, Max Paredes, Periférica, San Antonio, Sur (subdivida en Calacoto, Obrajes y Ovejuyo), Zongo, los límites corresponde a la gestión 2019. Los Macrodistritos están formados por los distritos. Información obtenida del Gobierno Autónomo Municipal de La Paz en fecha 20 octubre del 2020.

## Ficha técnica

- **Capa original:** `geonode:macrodistrito_gamlp_2019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_macrodistrito_gamlp_2019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_macrodistrito_gamlp_2019)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-68.261104, -16.608977, -67.623439, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_macrodistrito_gamlp_2019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_macrodistrito_gamlp_2019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_macrodistrito_gamlp_2019`).
[^metadata]: Metadatos de geonode:macrodistrito_gamlp_2019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_macrodistrito_gamlp_2019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_macrodistrito_gamlp_2019/datapackage.json`).
