---
type: "Dataset"
title: "indigenous_territories"
description: "Capa vectorial mapbiomas-colombia:indigenous_territories de MapBiomas archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mapbiomas"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_indigenous_territories"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_colombia_indigenous_territories)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_indigenous_territories/metadata.json"
    title: "Metadatos de mapbiomas-colombia:indigenous_territories en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_indigenous_territories/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "indigenous_territories"
    alt_label:
      - "mapbiomas-colombia:indigenous_territories"
      - "geodatosbolivia_mapbiomas_mapbiomas_colombia_indigenous_territories"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_indigenous_territories/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4445371
      sha256: "f4c3307a63dfdf595e2c25a1282f9139439819bc709fe93733558e16e3f9f58c"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_indigenous_territories/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20845056
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_indigenous_territories/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1412919
      sha256: "e433f743c12bec55861415754a64416d31fd2984beb8513c7f40fb6aaab2f9b2"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mapbiomas.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_indigenous_territories/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_indigenous_territories/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_indigenous_territories/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-78.6325, -4.1675, -66.8573, 12.4573]
---

# indigenous_territories

Capa vectorial mapbiomas-colombia:indigenous_territories de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-colombia:indigenous_territories`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_colombia_indigenous_territories`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_indigenous_territories)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 830
- **Extensión WGS84:** `[-78.6325, -4.1675, -66.8573, 12.4573]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_indigenous_territories/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_colombia_indigenous_territories) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_indigenous_territories`).
[^metadata]: Metadatos de mapbiomas-colombia:indigenous_territories en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_indigenous_territories/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_indigenous_territories/datapackage.json`).
