---
type: "Dataset"
title: "Muela del Diablo y Cerro Pachajalla - GAM La Paz"
description: "Información geográfica de la Muela del Diablo y Cerro Pachajalla, creado a través de la Ordenanza Municipal Nº 147/2000 HAM - HCM 117/2000, declarado como patrimonio natural paisajístico del Municipio de La Paz para su conservación y protección."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_muela_de_diablo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_muela_de_diablo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_muela_de_diablo/metadata.json"
    title: "Metadatos de geonode:mmaya_apm_muela_de_diablo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_muela_de_diablo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Muela del Diablo y Cerro Pachajalla - GAM La Paz"
    alt_label:
      - "geonode:mmaya_apm_muela_de_diablo"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_muela_de_diablo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_muela_de_diablo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4961
      sha256: "0a7d2a37c393e1728b1c7b96c51dc2146c5db1ae13b3bedcb03e1de96c8512d8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_muela_de_diablo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1096
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_muela_de_diablo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17602
      sha256: "d7e6368d80293d35884598f98266a84d2ea2aff0c185182e673c181c4c839dc6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_muela_de_diablo/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_muela_de_diablo/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_muela_de_diablo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.09123, -16.57494, -68.029695, -16.549648]
---

# Muela del Diablo y Cerro Pachajalla - GAM La Paz

Información geográfica de la Muela del Diablo y Cerro Pachajalla, creado a través de la Ordenanza Municipal Nº 147/2000 HAM - HCM 117/2000, declarado como patrimonio natural paisajístico del Municipio de La Paz para su conservación y protección.

## Ficha técnica

- **Capa original:** `geonode:mmaya_apm_muela_de_diablo`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_muela_de_diablo`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_muela_de_diablo)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.09123, -16.57494, -68.029695, -16.549648]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_muela_de_diablo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_muela_de_diablo) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_muela_de_diablo`).
[^metadata]: Metadatos de geonode:mmaya_apm_muela_de_diablo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_muela_de_diablo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_muela_de_diablo/datapackage.json`).
