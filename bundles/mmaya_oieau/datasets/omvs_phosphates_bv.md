---
type: "Dataset"
title: "OMVS_public_extraction_phosphate"
description: "Capa vectorial omvs:phosphates_bv de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_phosphates_bv"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_phosphates_bv)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_phosphates_bv/metadata.json"
    title: "Metadatos de omvs:phosphates_bv en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_phosphates_bv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_public_extraction_phosphate"
    alt_label:
      - "omvs:phosphates_bv"
      - "geodatosbolivia_mmaya_oieau_omvs_phosphates_bv"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_phosphates_bv/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2047
      sha256: "3a8e1e52feed9fd4a00382c7f4e4665030b0168b0d2411ee6f2d626075d801d7"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_phosphates_bv/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1360
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_phosphates_bv/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17263
      sha256: "4fd63c1caabf16bd21003b39cd871baf991c3e9fdfc1c74a4a4a790cd817bd75"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_phosphates_bv/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_phosphates_bv/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_phosphates_bv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-13.937332, 15.253862, -12.953154, 16.822086]
---

# OMVS_public_extraction_phosphate

Capa vectorial omvs:phosphates_bv de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:phosphates_bv`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_phosphates_bv`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_phosphates_bv)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-13.937332, 15.253862, -12.953154, 16.822086]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_phosphates_bv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_phosphates_bv) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_phosphates_bv`).
[^metadata]: Metadatos de omvs:phosphates_bv en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_phosphates_bv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_phosphates_bv/datapackage.json`).
