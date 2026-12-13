---
type: "Dataset"
title: "AD_Syndicat Intercommunal a Vocation Unique"
description: "Capa vectorial c_spea:orgareg_210 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_spea_orgareg_210"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_spea_orgareg_210)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_210/metadata.json"
    title: "Metadatos de c_spea:orgareg_210 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_210/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-19T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "AD_Syndicat Intercommunal a Vocation Unique"
    alt_label:
      - "c_spea:orgareg_210"
      - "geodatosbolivia_mmaya_oieau_c_spea_orgareg_210"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_spea_orgareg_210/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6472696
      sha256: "ca0bab751c9e093ab9bf2849bf22330238aaa760ae25d9d9b572dbdf1a17d774"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_spea_orgareg_210/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17557172
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_spea_orgareg_210/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 790327
      sha256: "b1ba4249412f0b9ed7f5b69bb2d9dbeb34fd691d21caf3f3de8dc000345b1244"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_210/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_210/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_210/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [0.825995, 42.614262, 7.448039, 50.141452]
---

# AD_Syndicat Intercommunal a Vocation Unique

Capa vectorial c_spea:orgareg_210 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_spea:orgareg_210`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_spea_orgareg_210`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_spea_orgareg_210)[^archive]
- **Fecha de archivado:** `2026-05-19`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 356
- **Extensión WGS84:** `[0.825995, 42.614262, 7.448039, 50.141452]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_210/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_spea_orgareg_210) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_spea_orgareg_210`).
[^metadata]: Metadatos de c_spea:orgareg_210 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_210/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_210/datapackage.json`).
