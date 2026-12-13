---
type: "Dataset"
title: "Mapa de distribución de la especie endémica Dicliptera Purpurascens en los Andes y la Amazonía"
description: "El mapa representa la distribucion espacial de la especie endémica Dicliptera Purpurascens de la familia Acanthaceae. Esta especie se encuentra concentrada en los ecosistemas asociados a las laderas que descienden hacia las tierras bajas del Amazonas en los Andes centrales del Perú y la Llanura Cha…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_diclipterapurpurascens"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_diclipterapurpurascens)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diclipterapurpurascens/metadata.json"
    title: "Metadatos de geonode:diclipterapurpurascens en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diclipterapurpurascens/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de distribución de la especie endémica Dicliptera Purpurascens en los Andes y la Amazonía"
    alt_label:
      - "geonode:diclipterapurpurascens"
      - "geodatosbolivia_presidencia_geobolivia_geonode_diclipterapurpurascens"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_diclipterapurpurascens/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10877
      sha256: "18915893636ff298be94d3878f785a413cd88d8291e748b581a7abb16411ebac"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_diclipterapurpurascens/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 211630
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_diclipterapurpurascens/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26650
      sha256: "c186df44ecebde00138d77a30f49894dd6bb46f3096602a82369615d994c130c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diclipterapurpurascens/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diclipterapurpurascens/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diclipterapurpurascens/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.774994, -17.508331, -63.891661, -12.616664]
---

# Mapa de distribución de la especie endémica Dicliptera Purpurascens en los Andes y la Amazonía

El mapa representa la distribucion espacial de la especie endémica Dicliptera Purpurascens de la familia Acanthaceae. Esta especie se encuentra concentrada en  los ecosistemas asociados a las laderas que descienden hacia las tierras bajas del Amazonas en los Andes centrales del Perú y la Llanura Chaco Beniana en Bolivia.

## Ficha técnica

- **Capa original:** `geonode:diclipterapurpurascens`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_diclipterapurpurascens`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_diclipterapurpurascens)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 156
- **Extensión WGS84:** `[-73.774994, -17.508331, -63.891661, -12.616664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diclipterapurpurascens/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_diclipterapurpurascens) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_diclipterapurpurascens`).
[^metadata]: Metadatos de geonode:diclipterapurpurascens en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diclipterapurpurascens/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diclipterapurpurascens/datapackage.json`).
