---
type: "Dataset"
title: "AD_Syndicat Intercommunal a Vocations Multiples"
description: "Capa vectorial c_spea:orgareg_209 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_spea_orgareg_209"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_spea_orgareg_209)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_209/metadata.json"
    title: "Metadatos de c_spea:orgareg_209 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_209/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-19T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "AD_Syndicat Intercommunal a Vocations Multiples"
    alt_label:
      - "c_spea:orgareg_209"
      - "geodatosbolivia_mmaya_oieau_c_spea_orgareg_209"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_spea_orgareg_209/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3515205
      sha256: "96f82505e1c49c16e77d527388fa7bfcb02d7389dec8322c15262100ab31de33"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_spea_orgareg_209/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8216318
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_spea_orgareg_209/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 400018
      sha256: "53f07f49a840b07b4af050d6be216f7fff8c8bc1ed93f60869c65c4c83be23c5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_209/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_209/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_209/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [1.403899, 42.772316, 7.718984, 50.169299]
---

# AD_Syndicat Intercommunal a Vocations Multiples

Capa vectorial c_spea:orgareg_209 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_spea:orgareg_209`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_spea_orgareg_209`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_spea_orgareg_209)[^archive]
- **Fecha de archivado:** `2026-05-19`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 114
- **Extensión WGS84:** `[1.403899, 42.772316, 7.718984, 50.169299]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_209/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_spea_orgareg_209) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_spea_orgareg_209`).
[^metadata]: Metadatos de c_spea:orgareg_209 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_209/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_orgareg_209/datapackage.json`).
