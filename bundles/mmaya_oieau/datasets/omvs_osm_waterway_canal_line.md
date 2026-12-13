---
type: "Dataset"
title: "OMVS_SW_OSM_waterway_canal_line"
description: "Capa vectorial omvs:OSM_waterway_canal_line de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_oieau"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_osm_waterway_canal_line"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_osm_waterway_canal_line)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_waterway_canal_line/metadata.json"
    title: "Metadatos de omvs:OSM_waterway_canal_line en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_waterway_canal_line/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_SW_OSM_waterway_canal_line"
    alt_label:
      - "omvs:OSM_waterway_canal_line"
      - "geodatosbolivia_mmaya_oieau_omvs_osm_waterway_canal_line"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_osm_waterway_canal_line/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 99283
      sha256: "876ee6f8b0b35456172dc67e6c0fc7cd91ef5dd61b92e42e1d8aa7bf2005f62d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_osm_waterway_canal_line/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 459835
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_osm_waterway_canal_line/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43283
      sha256: "7769465ad6b39fd592860cd99038436fa06c101f75dbebf12c41dc78fe659184"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_oieau.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_waterway_canal_line/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_waterway_canal_line/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_waterway_canal_line/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-16.468466, 11.853293, -8.147178, 16.91598]
---

# OMVS_SW_OSM_waterway_canal_line

Capa vectorial omvs:OSM_waterway_canal_line de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:OSM_waterway_canal_line`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_osm_waterway_canal_line`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_osm_waterway_canal_line)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 575
- **Extensión WGS84:** `[-16.468466, 11.853293, -8.147178, 16.91598]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_waterway_canal_line/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_osm_waterway_canal_line) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_osm_waterway_canal_line`).
[^metadata]: Metadatos de omvs:OSM_waterway_canal_line en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_waterway_canal_line/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_waterway_canal_line/datapackage.json`).
