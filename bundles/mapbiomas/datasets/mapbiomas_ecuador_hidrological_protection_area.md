---
type: "Dataset"
title: "hidrological_protection_area"
description: "Capa vectorial mapbiomas-ecuador:hidrological_protection_area de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_hidrological_protection_area"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_hidrological_protection_area)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_hidrological_protection_area/metadata.json"
    title: "Metadatos de mapbiomas-ecuador:hidrological_protection_area en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_hidrological_protection_area/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "hidrological_protection_area"
    alt_label:
      - "mapbiomas-ecuador:hidrological_protection_area"
      - "geodatosbolivia_mapbiomas_mapbiomas_ecuador_hidrological_protection_area"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_hidrological_protection_area/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 136249
      sha256: "773d625e48f7a40bdec6c455c8a0fa226ee888b3abbcf4f416deca018589e40d"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_hidrological_protection_area/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 738129
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_hidrological_protection_area/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42088
      sha256: "d40bf120a00eb42803aa4543bf6f3e3639f36aa02cf1dd35a23f68ee7a25a495"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_hidrological_protection_area/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_hidrological_protection_area/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_hidrological_protection_area/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-80.0474, -3.6194, -77.3283, 0.8423]
---

# hidrological_protection_area

Capa vectorial mapbiomas-ecuador:hidrological_protection_area de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-ecuador:hidrological_protection_area`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_ecuador_hidrological_protection_area`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_hidrological_protection_area)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 21
- **Extensión WGS84:** `[-80.0474, -3.6194, -77.3283, 0.8423]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_hidrological_protection_area/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_hidrological_protection_area) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_hidrological_protection_area`).
[^metadata]: Metadatos de mapbiomas-ecuador:hidrological_protection_area en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_hidrological_protection_area/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_hidrological_protection_area/datapackage.json`).
