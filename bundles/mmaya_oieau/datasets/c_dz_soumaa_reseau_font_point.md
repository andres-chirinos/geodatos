---
type: "Dataset"
title: "DZ_MO_Forages, piézomètres, puits"
description: "Capa vectorial c_dz:Soumaa_reseau_font_point de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_dz_soumaa_reseau_font_point"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_dz_soumaa_reseau_font_point)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_soumaa_reseau_font_point/metadata.json"
    title: "Metadatos de c_dz:Soumaa_reseau_font_point en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_soumaa_reseau_font_point/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "DZ_MO_Forages, piézomètres, puits"
    alt_label:
      - "c_dz:Soumaa_reseau_font_point"
      - "geodatosbolivia_mmaya_oieau_c_dz_soumaa_reseau_font_point"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_dz_soumaa_reseau_font_point/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9013
      sha256: "9cef701f724c5ab33ba22f85b1af0abfb0067947a0635e0ec4fa2608e101d74e"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_dz_soumaa_reseau_font_point/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 32527
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_dz_soumaa_reseau_font_point/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25708
      sha256: "a1e707f646331ebd808bc40bed3476ea94ade33e1e198ff2cea6f24b9d9cc2ca"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_soumaa_reseau_font_point/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_soumaa_reseau_font_point/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_soumaa_reseau_font_point/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [2.572764, 36.44581, 3.35633, 36.774487]
---

# DZ_MO_Forages, piézomètres, puits

Capa vectorial c_dz:Soumaa_reseau_font_point de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_dz:Soumaa_reseau_font_point`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_dz_soumaa_reseau_font_point`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_dz_soumaa_reseau_font_point)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 86
- **Extensión WGS84:** `[2.572764, 36.44581, 3.35633, 36.774487]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_soumaa_reseau_font_point/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_dz_soumaa_reseau_font_point) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_dz_soumaa_reseau_font_point`).
[^metadata]: Metadatos de c_dz:Soumaa_reseau_font_point en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_soumaa_reseau_font_point/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_dz_soumaa_reseau_font_point/datapackage.json`).
