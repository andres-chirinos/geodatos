---
type: "Dataset"
title: "Piña comunidades, Bolivia"
description: "El mapa muestra las comunidades que cultivan piña en el territorio nacional. Dato obtenido del geoportal del Observatorio Agroambiental Productivo en noviembre del 2022."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pina_comunidad"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pina_comunidad)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pina_comunidad/metadata.json"
    title: "Metadatos de geonode:pina_comunidad en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pina_comunidad/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Piña comunidades, Bolivia"
    alt_label:
      - "geonode:pina_comunidad"
      - "geodatosbolivia_presidencia_geobolivia_geonode_pina_comunidad"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pina_comunidad/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 138468
      sha256: "c8678c028d90b72e3cf2b935e9ec61710caa207ccfa362f26c2b85428de53238"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pina_comunidad/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 742537
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pina_comunidad/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 127602
      sha256: "3fd8f283edaa73ebd6a0cf7158d1d5d1761b8f2f23837ff74ba9a3c2674ec4a7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pina_comunidad/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pina_comunidad/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pina_comunidad/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.480492, -22.393191, -58.341389, -9.849204]
---

# Piña comunidades, Bolivia

El mapa muestra las comunidades que cultivan piña en el territorio nacional. Dato obtenido del geoportal del Observatorio Agroambiental Productivo en noviembre del 2022.

## Ficha técnica

- **Capa original:** `geonode:pina_comunidad`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_pina_comunidad`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pina_comunidad)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1427
- **Extensión WGS84:** `[-69.480492, -22.393191, -58.341389, -9.849204]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pina_comunidad/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pina_comunidad) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pina_comunidad`).
[^metadata]: Metadatos de geonode:pina_comunidad en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pina_comunidad/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pina_comunidad/datapackage.json`).
