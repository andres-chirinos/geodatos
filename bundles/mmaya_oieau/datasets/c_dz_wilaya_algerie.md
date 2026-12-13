---
type: "Dataset"
title: "DZ_AD_Wilaya"
description: "Capa vectorial c_dz:Wilaya_algerie de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_dz_wilaya_algerie"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_dz_wilaya_algerie)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_wilaya_algerie/metadata.json"
    title: "Metadatos de c_dz:Wilaya_algerie en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_wilaya_algerie/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "DZ_AD_Wilaya"
    alt_label:
      - "c_dz:Wilaya_algerie"
      - "geodatosbolivia_mmaya_oieau_c_dz_wilaya_algerie"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_dz_wilaya_algerie/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1453138
      sha256: "33bf8d80b32673e0633f9a2a2e9a460c84621855356abe7ad5032e806342aa35"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_dz_wilaya_algerie/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5115121
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_dz_wilaya_algerie/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 379057
      sha256: "e02355384b0ed36edf6917b17e27f14a88f88ee151be6abf24d2de36f4956525"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_wilaya_algerie/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_wilaya_algerie/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_wilaya_algerie/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-8.683645, 18.954418, 11.998561, 37.087915]
---

# DZ_AD_Wilaya

Capa vectorial c_dz:Wilaya_algerie de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_dz:Wilaya_algerie`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_dz_wilaya_algerie`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_dz_wilaya_algerie)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 58
- **Extensión WGS84:** `[-8.683645, 18.954418, 11.998561, 37.087915]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_wilaya_algerie/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_dz_wilaya_algerie) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_dz_wilaya_algerie`).
[^metadata]: Metadatos de c_dz:Wilaya_algerie en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_wilaya_algerie/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_wilaya_algerie/datapackage.json`).
